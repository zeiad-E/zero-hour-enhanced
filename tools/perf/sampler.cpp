// External sampling profiler for the 32-bit game. Reads symbols from the PDB; the game itself is not modified.
// usage: sampler pid ff <logicFrame>          fast-forward the running replay to a logic frame
//        sampler pid dump <out.csv>           list all live objects
//        sampler pid set <GlobalData bool> <0|1>
//        sampler pid cam <playerIndex>        let the replay drive the camera
//        sampler pid rec <seconds> <out.txt>  sample the main thread and write a report
#include <windows.h>
#include <dbghelp.h>
#include <tlhelp32.h>
#include <psapi.h>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
#pragma comment(lib,"dbghelp") 
#pragma comment(lib,"psapi")
#pragma comment(lib,"user32")
#pragma comment(lib,"winmm")
using namespace std;
static HANDLE H; static DWORD64 Base;
static DWORD rd(DWORD a){DWORD v=0;ReadProcessMemory(H,(void*)a,&v,4,0);return v;}
static DWORD sym(const char*n){char b[sizeof(SYMBOL_INFO)+512]={};auto s=(SYMBOL_INFO*)b;s->SizeOfStruct=sizeof(SYMBOL_INFO);s->MaxNameLen=512;
	if(!SymFromName(H,n,s)){printf("no symbol %s\n",n);exit(2);}return (DWORD)s->Address;}
static int memberIn(ULONG type,const wstring&m){ // offset of a member, searching base classes
	DWORD n=0;SymGetTypeInfo(H,Base,type,TI_GET_CHILDRENCOUNT,&n);if(!n)return -1;
	vector<char> b(sizeof(TI_FINDCHILDREN_PARAMS)+n*4);auto p=(TI_FINDCHILDREN_PARAMS*)b.data();p->Count=n;p->Start=0;SymGetTypeInfo(H,Base,type,TI_FINDCHILDREN,p);
	for(DWORD i=0;i<n;i++){DWORD tag=0;SymGetTypeInfo(H,Base,p->ChildId[i],TI_GET_SYMTAG,&tag);DWORD off=0;
		if(tag==7){WCHAR*w=0;if(SymGetTypeInfo(H,Base,p->ChildId[i],TI_GET_SYMNAME,&w)&&w){bool eq=m==w;LocalFree(w);if(eq&&SymGetTypeInfo(H,Base,p->ChildId[i],TI_GET_OFFSET,&off))return off;}}
		if(tag==18){DWORD t=0;SymGetTypeInfo(H,Base,p->ChildId[i],TI_GET_TYPEID,&t);SymGetTypeInfo(H,Base,p->ChildId[i],TI_GET_OFFSET,&off);int r=memberIn(t,m);if(r>=0)return r+off;}}
	return -1;}
static int member(const char*cls,const wchar_t*m){char b[sizeof(SYMBOL_INFO)+512]={};auto s=(SYMBOL_INFO*)b;s->SizeOfStruct=sizeof(SYMBOL_INFO);s->MaxNameLen=512;
	int r=-1;if(SymGetTypeFromName(H,Base,cls,s))r=memberIn(s->TypeIndex,m);if(r<0){printf("no member %s::%ls\n",cls,m);exit(3);}return r;}
struct Sample{CONTEXT c;double t;DWORD logic,client;DWORD off,len;};
static vector<BYTE> pool;static const Sample*cur;static DWORD64 lastA;static DWORD lastN;static void*lastB;
static BOOL CALLBACK rmem(HANDLE,DWORD64 a,PVOID b,DWORD n,LPDWORD got){DWORD sp=cur->c.Esp;
	lastA=a;lastN=n;lastB=b;if(a>0xffffffffull)return FALSE;if(a>=sp&&a+n<=(DWORD64)sp+cur->len){memcpy(b,&pool[cur->off+(DWORD)(a-sp)],n);if(got)*got=n;return TRUE;}
	SIZE_T g=0;BOOL ok=ReadProcessMemory(H,(void*)(DWORD)a,b,n,&g);if(got)*got=(DWORD)g;return ok;}
static map<DWORD,string> names;
static const string&nameOf(DWORD a){auto it=names.find(a);if(it!=names.end())return it->second;
	char b[sizeof(SYMBOL_INFO)+512]={};auto s=(SYMBOL_INFO*)b;s->SizeOfStruct=sizeof(SYMBOL_INFO);s->MaxNameLen=512;DWORD64 d=0;IMAGEHLP_MODULE64 m={sizeof(m)};
	string r;bool hasM=SymGetModuleInfo64(H,a,&m)!=0;bool game=hasM&&m.BaseOfImage==Base;
	if(game&&SymFromAddr(H,a,&d,s))r=s->Name;else r=hasM?string("[")+m.ModuleName+"]":"[?]";
	return names[a]=r;}
static double now(){static LARGE_INTEGER f;LARGE_INTEGER c;if(!f.QuadPart)QueryPerformanceFrequency(&f);QueryPerformanceCounter(&c);return (double)c.QuadPart/f.QuadPart;}
static LONG WINAPI onCrash(EXCEPTION_POINTERS*e){printf("sampler crash %lx addr %lx\n",e->ExceptionRecord->ExceptionCode,(DWORD)e->ExceptionRecord->ExceptionInformation[1]);
	printf("rmem a=%llx n=%lx b=%p esp=%lx off=%lx len=%lx pool=%zx@%p\n",lastA,lastN,lastB,cur->c.Esp,cur->off,cur->len,pool.size(),pool.data());HANDLE me=GetCurrentProcess();SymInitialize(me,0,TRUE);CONTEXT c=*e->ContextRecord;STACKFRAME64 f={};f.AddrPC.Offset=c.Eip;f.AddrFrame.Offset=c.Ebp;f.AddrStack.Offset=c.Esp;f.AddrPC.Mode=f.AddrFrame.Mode=f.AddrStack.Mode=AddrModeFlat;
	for(int i=0;i<12&&StackWalk64(IMAGE_FILE_MACHINE_I386,me,GetCurrentThread(),&f,&c,0,SymFunctionTableAccess64,SymGetModuleBase64,0);i++){char q[sizeof(SYMBOL_INFO)+256]={};auto s=(SYMBOL_INFO*)q;s->SizeOfStruct=sizeof(SYMBOL_INFO);s->MaxNameLen=256;DWORD64 d=0;SymFromAddr(me,f.AddrPC.Offset,&d,s);printf("  %s+%llx\n",s->Name,d);}
	return EXCEPTION_EXECUTE_HANDLER;}
int main(int ac,char**av){
	setvbuf(stdout,0,_IONBF,0);SetUnhandledExceptionFilter(onCrash);
	if(ac<4)return 1;DWORD pid=atoi(av[1]);H=OpenProcess(PROCESS_ALL_ACCESS,0,pid);if(!H){printf("open failed %lu\n",GetLastError());return 1;}
	SymSetOptions(SYMOPT_UNDNAME|SYMOPT_FAIL_CRITICAL_ERRORS|SYMOPT_DEFERRED_LOADS|SYMOPT_LOAD_LINES);HMODULE mods[1];DWORD need;EnumProcessModules(H,mods,sizeof(mods),&need);Base=(DWORD)mods[0];
	char exe[MAX_PATH];GetModuleFileNameExA(H,mods[0],exe,MAX_PATH);string dir(exe);dir.resize(dir.rfind('\\'));
	if(!SymInitialize(H,dir.c_str(),TRUE)){printf("syminit %lu\n",GetLastError());return 1;}
	DWORD gl=sym("TheGameLogic"),gc=sym("TheGameClient"),gd=sym("TheWritableGlobalData");
	int oF=member("GameLogic",L"m_frame"),oObj=member("GameLogic",L"m_objList"),oNext=member("Object",L"m_next"),oC=member("GameClient",L"m_frame"),oFast=member("GlobalData",L"m_TiVOFastMode");
	auto logic=[&]{DWORD p=rd(gl);return p?rd(p+oF):0;};DWORD fc=sym("WW3D::FrameCount");auto client=[&]{return rd(fc);};
	auto objects=[&]{int n=0;DWORD p=rd(gl);for(DWORD o=p?rd(p+oObj):0;o&&n<200000;o=rd(o+oNext))n++;return n;};
	timeBeginPeriod(1);
	if(!strcmp(av[2],"ff")){DWORD target=atoi(av[3]);double t0=now(),last=0;DWORD prev=~0u,stuck=0;
		while(now()-t0<540){DWORD code;GetExitCodeProcess(H,&code);if(code!=STILL_ACTIVE){printf("game exited %lx\n",code);return 5;}
			DWORD f=logic();if(f>=target)break;
			if(f>5){BYTE on=1;WriteProcessMemory(H,(void*)(rd(gd)+oFast),&on,1,0);}
			if(now()-last>10){last=now();printf("t=%3.0fs logic=%lu objects=%d\n",now()-t0,f,objects());fflush(stdout);if(f==prev&&++stuck>=5){puts("stuck");return 6;}prev=f;}
			Sleep(5);}
		BYTE off=0;WriteProcessMemory(H,(void*)(rd(gd)+oFast),&off,1,0);printf("at logic=%lu objects=%d after %.0fs\n",logic(),objects(),now()-t0);return 0;}
	if(!strcmp(av[2],"dump")){int mI=member("Object",L"m_id"),mT=member("Object",L"m_team"),mP=member("Team",L"m_proto"),mO=member("TeamPrototype",L"m_owningPlayer"),mX=member("Player",L"m_playerIndex"),mTm=member("Thing",L"m_template"),mN=member("ThingTemplate",L"m_nameString"),mC=member("Thing",L"m_cachedPos");
		FILE*o=fopen(av[3],"w");fprintf(o,"id,name,player,x,y,z\n");DWORD p=rd(gl);for(DWORD ob=rd(p+oObj);ob;ob=rd(ob+oNext)){DWORD t=rd(ob+mT),pr=t?rd(t+mP):0,pl=pr?rd(pr+mO):0;char nm[80]={};DWORD d=rd(rd(ob+mTm)+mN);if(d)ReadProcessMemory(H,(void*)(d+4),nm,79,0);float c[3];ReadProcessMemory(H,(void*)(ob+mC),c,12,0);
			fprintf(o,"%lu,%s,%ld,%.0f,%.0f,%.0f\n",rd(ob+mI),nm,pl?(long)rd(pl+mX):-1L,c[0],c[1],c[2]);}fclose(o);printf("logic %lu objects %d\n",logic(),objects());return 0;}
	if(!strcmp(av[2],"contacts")){ // size of the collision pair list while the game is processing it
		DWORD cl=sym("TheContactList");int mL=member("PartitionContactList",L"m_contactList"),mNx=member("PartitionContactListNode",L"m_next"),mHv=member("PartitionContactListNode",L"m_hashValue"),mA=member("PartitionContactListNode",L"m_obj"),mB=member("PartitionContactListNode",L"m_other"),mOb=member("PartitionData",L"m_object"),mTm=member("Thing",L"m_template"),mN=member("ThingTemplate",L"m_nameString");
		HWND w=0;struct F{DWORD pid;HWND w;}fw={pid,0};EnumWindows([](HWND w,LPARAM l)->BOOL{auto f=(F*)l;DWORD p;GetWindowThreadProcessId(w,&p);if(p==f->pid&&IsWindowVisible(w)){f->w=w;return FALSE;}return TRUE;},(LPARAM)&fw);
		HANDLE T=OpenThread(THREAD_ALL_ACCESS,0,GetWindowThreadProcessId(fw.w,0));double t0=now();int best=0;
		while(now()-t0<atof(av[3])){Sleep(15);SuspendThread(T);CONTEXT cc={CONTEXT_CONTROL};GetThreadContext(T,&cc);DWORD L=rd(cl);int n=0;map<DWORD,int> h;vector<DWORD> nodes;if(L){for(DWORD c=rd(L+mL);c&&n<2000000;c=rd(c+mNx)){n++;h[rd(c+mHv)]++;nodes.push_back(c);}}map<string,int> kinds;
			if(n>best)for(DWORD c:nodes){string k[2];for(int e=0;e<2;e++){DWORD pd=rd(c+(e?mB:mA)),ob=pd?rd(pd+mOb):0,tm=ob?rd(ob+mTm):0,d=tm?rd(tm+mN):0;char nm[64]={};if(d)ReadProcessMemory(H,(void*)(d+4),nm,63,0);string q(nm);k[e]=!ob?"done":q=="GenericDebris"?"debris":q.find("Hull")!=string::npos||q.find("Hulk")!=string::npos||q.find("Debris")!=string::npos?"wreck":q.find("Infantry")!=string::npos?"infantry":"other";}if(k[1]<k[0])swap(k[0],k[1]);kinds[k[0]+"-"+k[1]]++;}
			ResumeThread(T);
			if(n>best){best=n;int mx=0;for(auto&x:h)mx=max(mx,x.second);printf("logic %lu pairs %d buckets used %zu longest chain %d\n",logic(),n,h.size(),mx);for(auto&x:kinds)printf("   %s %d\n",x.first.c_str(),x.second);}}
		return 0;}
	if(!strcmp(av[2],"span")){ // wall time between two logic frames, at normal speed: pid span <from> <to>
		DWORD f0=atoi(av[3]),f1=atoi(av[4]);while(logic()<f0)Sleep(1);double t0=now();DWORD a=logic(),c0=client();int most=0;while(logic()<f1){int n=objects();if(n>most)most=n;Sleep(200);}
		double el=now()-t0;printf("frames %lu-%lu in %.1fs = %.1f logic/s, %.1f render/s, most objects %d\n",a,logic(),el,(logic()-a)/el,(client()-c0)/el,most);return 0;}
	if(!strcmp(av[2],"hash")){ // object table size against the object list length, with the game stopped
		DWORD t0=0;HANDLE sn=CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD,0);THREADENTRY32 te={sizeof(te)};vector<HANDLE> th;for(BOOL ok=Thread32First(sn,&te);ok;ok=Thread32Next(sn,&te))if(te.th32OwnerProcessID==pid){HANDLE h=OpenThread(THREAD_ALL_ACCESS,0,te.th32ThreadID);SuspendThread(h);th.push_back(h);}
		int n=objects();DWORD b=rd(gl)+member("GameLogic",L"m_objHash");printf("list %d table",n);for(int k=0;k<5;k++)printf(" %lu",rd(b+4*k));puts("");for(HANDLE h:th)ResumeThread(h);return 0;}
	if(!strcmp(av[2],"lights")){ // pid lights <count|trim|none> [until frame]: count dynamic lights; trim unlinks the disabled ones, none unlinks all (test process only)
		int oN=member("MultiListNodeClass",L"Next"),oP=member("MultiListNodeClass",L"Prev"),oO=member("MultiListNodeClass",L"Object"),oE=member("W3DDynamicLight",L"m_enabled")-(member("W3DDynamicLight",L"ListNode")-member("MultiListObjectClass",L"ListNode"));
		DWORD hd=rd(sym("W3DDisplay::m_3DScene"))+member("RTS3DScene",L"m_dynamicLightList")+member("GenericMultiListClass",L"Head"),until=ac>4?atoi(av[4]):0;bool trim=!strcmp(av[3],"trim"),none=!strcmp(av[3],"none");
		auto wr=[&](DWORD x,DWORD v){WriteProcessMemory(H,(void*)x,&v,4,0);};int rounds=0;double sumT=0,sumE=0,held=0;bool stop=trim||none||!strcmp(av[3],"hold");
		vector<HANDLE> th;{HANDLE sn=CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD,0);THREADENTRY32 te={sizeof(te)};for(BOOL ok=Thread32First(sn,&te);ok;ok=Thread32Next(sn,&te))if(te.th32OwnerProcessID==pid)th.push_back(OpenThread(THREAD_ALL_ACCESS,0,te.th32ThreadID));CloseHandle(sn);}
		do{double h0=now();if(stop)for(HANDLE h:th)SuspendThread(h);
			int t=0,e=0;for(DWORD n=rd(hd+oN);n&&n!=hd&&t<20000;){DWORD nx=rd(n+oN);bool en=(rd(rd(n+oO)+oE)&255)!=0;t++;e+=en;if(none||(trim&&!en)){DWORD p=rd(n+oP);wr(p+oN,nx);wr(nx+oP,p);}n=nx;}
			if(stop){for(HANDLE h:th)ResumeThread(h);held+=now()-h0;}rounds++;sumT+=t;sumE+=e;Sleep(500);}while(logic()<until);
		printf("lights total %.0f enabled %.0f (average of %d looks), game held %.2fs\n",sumT/rounds,sumE/rounds,rounds,held);return 0;}
	if(!strcmp(av[2],"look")){DWORD v=rd(sym("TheTacticalView"));int o=member("View",L"m_pos");float p[2]={(float)atof(av[3]),(float)atof(av[4])};BYTE one=1; // move the camera
		WriteProcessMemory(H,(void*)(v+o),p,8,0);WriteProcessMemory(H,(void*)(v+member("W3DView",L"m_recalcCamera")),&one,1,0);return 0;}
	if(!strcmp(av[2],"angle")){DWORD v=rd(sym("TheTacticalView"));float g=(float)atof(av[3]);BYTE one=1;WriteProcessMemory(H,(void*)(v+member("View",L"m_angle")),&g,4,0);WriteProcessMemory(H,(void*)(v+member("W3DView",L"m_recalcCamera")),&one,1,0);return 0;} // turn the camera, in radians
	if(!strcmp(av[2],"view")){DWORD v=rd(sym("TheTacticalView"));auto f=[&](const wchar_t*m){DWORD x=rd(v+member("View",m));return *(float*)&x;}; // camera height state
		printf("wanted height %.0f now %.0f limits %.0f-%.0f zoom %.2f pos %.0f %.0f\n",f(L"m_heightAboveGround"),f(L"m_currentHeightAboveGround"),f(L"m_minHeightAboveGround"),f(L"m_maxHeightAboveGround"),f(L"m_zoom"),f(L"m_pos"),[&]{DWORD x=rd(v+member("View",L"m_pos")+4);return *(float*)&x;}());return 0;}
	if(!strcmp(av[2],"set")){wchar_t w[80];mbstowcs(w,av[3],80);BYTE v=(BYTE)atoi(av[4]);WriteProcessMemory(H,(void*)(rd(gd)+member("GlobalData",w)),&v,1,0);printf("%s = %d\n",av[3],v);return 0;}
	if(!strcmp(av[2],"pause")){BYTE v=(BYTE)atoi(av[3]);WriteProcessMemory(H,(void*)(rd(sym("TheGameLogic"))+member("GameLogic",L"m_gamePaused")),&v,1,0);printf("paused %d\n",v);return 0;} // logic stands still, drawing goes on
	if(!strcmp(av[2],"cam")){int i=atoi(av[3]);BYTE on=1;WriteProcessMemory(H,(void*)(rd(gd)+member("GlobalData",L"m_useCameraInReplay")),&on,1,0);DWORD pl=rd(rd(sym("ThePlayerList"))+member("PlayerList",L"m_players")+4*i);WriteProcessMemory(H,(void*)(rd(sym("TheControlBar"))+member("ControlBar",L"m_observerLookAtPlayer")),&pl,4,0);printf("camera follows replay, player %d = %lx\n",i,pl);return 0;}
	double secs=atof(av[3]);HWND wnd=0;struct F{DWORD pid;HWND w;}fw={pid,0};
	EnumWindows([](HWND w,LPARAM l)->BOOL{auto f=(F*)l;DWORD p;GetWindowThreadProcessId(w,&p);if(p==f->pid&&IsWindowVisible(w)){f->w=w;return FALSE;}return TRUE;},(LPARAM)&fw);
	DWORD tid=GetWindowThreadProcessId(fw.w,0);HANDLE T=OpenThread(THREAD_ALL_ACCESS,0,tid);if(!T){puts("no main thread");return 1;}
	vector<Sample> S;pool.reserve(256u<<20);static BYTE buf[24576];int o0=objects();PROCESS_MEMORY_COUNTERS_EX pm={sizeof(pm)};
	FILETIME a,b,k0,u0,k1,u1;GetThreadTimes(T,&a,&b,&k0,&u0);double t0=now();
	while(now()-t0<secs&&pool.size()<(240u<<20)){Sleep(6);Sample s={};s.c.ContextFlags=CONTEXT_FULL;
		if(SuspendThread(T)==(DWORD)-1)break;
		if(GetThreadContext(T,&s.c)){SIZE_T g=0;DWORD n=sizeof(buf);MEMORY_BASIC_INFORMATION mi;if(VirtualQueryEx(H,(void*)s.c.Esp,&mi,sizeof(mi))){DWORD end=(DWORD)mi.BaseAddress+mi.RegionSize;n=min(n,end-s.c.Esp);}
			ReadProcessMemory(H,(void*)s.c.Esp,buf,n,&g);s.t=now()-t0;s.logic=logic();s.client=client();ResumeThread(T);
			s.off=(DWORD)pool.size();s.len=(DWORD)g;pool.insert(pool.end(),buf,buf+g);S.push_back(s);}
		else ResumeThread(T);}
	double el=now()-t0;GetThreadTimes(T,&a,&b,&k1,&u1);int o1=objects();GetProcessMemoryInfo(H,(PROCESS_MEMORY_COUNTERS*)&pm,sizeof(pm));
	auto ft=[](FILETIME f){return ((ULONGLONG)f.dwHighDateTime<<32|f.dwLowDateTime)/1e7;};
	printf("captured %zu samples\n",S.size());map<string,int> inc,exc,lin;map<string,int> tree;vector<string> chain(S.size());SymRefreshModuleList(H);
	for(auto&s:S){cur=&s;CONTEXT c=s.c;STACKFRAME64 f={};f.AddrPC.Offset=c.Eip;f.AddrFrame.Offset=c.Ebp;f.AddrStack.Offset=c.Esp;f.AddrPC.Mode=f.AddrFrame.Mode=f.AddrStack.Mode=AddrModeFlat;
		vector<string> st;for(int i=0;i<90&&StackWalk64(IMAGE_FILE_MACHINE_I386,H,T,&f,&c,rmem,SymFunctionTableAccess64,SymGetModuleBase64,0);i++){if(!f.AddrPC.Offset)break;st.push_back(nameOf((DWORD)f.AddrPC.Offset-(i?1:0)));}
		if(st.empty())continue;exc[st[0]]++;{IMAGEHLP_LINE64 l={sizeof(l)};DWORD d=0;if(SymGetLineFromAddr64(H,s.c.Eip,&d,&l)){string fn(l.FileName);lin[fn.substr(fn.find_last_of("\\/")+1)+":"+to_string(l.LineNumber)+"  "+st[0]]++;}}set<string> u(st.begin(),st.end());for(auto&x:u)inc[x]++;for(int i=min((int)st.size()-1,40);i>=0;i--)if(st[i]!="GameMain"&&st[i].find("WinMain")==string::npos&&(i==0||st[i]!=st[i-1]))chain[&s-&S[0]]+=(chain[&s-&S[0]].empty()?"":" > ")+st[i];
		// call tree below GameEngine::update, eight levels
		int g=-1;for(int i=(int)st.size()-1;i>=0;i--)if(st[i]=="GameEngine::execute"||st[i]=="GameEngine::update"){g=i;if(st[i]=="GameEngine::update")break;}
		string path;if(g<0)tree["(outside)"]++;else for(int i=g,d=0;i>=0&&d<8;i--,d++){path+=(d?" > ":"")+st[i];tree[path]++;}}
	puts("walked");vector<double> lf,cf;for(int w=0;w<2;w++){double last=-1;DWORD pv=0;for(auto&s:S){DWORD v=w?s.client:s.logic;if(last<0){last=s.t;pv=v;}else if(v!=pv){(w?cf:lf).push_back((s.t-last)*1000/max(1ul,v-pv));last=s.t;pv=v;}}}
	auto pc=[](vector<double> v,double q){if(v.empty())return 0.;sort(v.begin(),v.end());return v[(size_t)(q*(v.size()-1))];};
	FILE*o=fopen(av[4],"w");double N=(double)S.size();
	auto head=[&](FILE*x){fprintf(x,"samples %.0f in %.1fs | logic %lu->%lu = %.1f/s | render %.1f/s | main thread busy %.0f%% (kernel %.0f%%) | objects %d->%d | private %lluMB\n",N,el,S.front().logic,S.back().logic,(S.back().logic-S.front().logic)/el,(S.back().client-S.front().client)/el,
		100*(ft(k1)+ft(u1)-ft(k0)-ft(u0))/el,100*(ft(k1)-ft(k0))/el,o0,o1,(ULONGLONG)pm.PrivateUsage>>20);
		fprintf(x,"render frame ms: median %.1f p95 %.1f p99 %.1f max %.1f\n",pc(cf,.5),pc(cf,.95),pc(cf,.99),pc(cf,1));};
	head(stdout);head(o);auto dump=[&](const char*t,map<string,int>&m,size_t n){vector<pair<int,string>> v;for(auto&x:m)v.push_back({x.second,x.first});sort(v.rbegin(),v.rend());fprintf(o,"\n== %s\n",t);for(size_t i=0;i<v.size()&&i<n;i++)fprintf(o,"%6.2f%%  %s\n",100*v[i].first/N,v[i].second.c_str());};
	dump("inclusive",inc,140);dump("self",exc,70);dump("lines",lin,40);
	fprintf(o,"\n== tree (>=1%%)\n");for(auto&x:tree)if(x.second/N>=.01){int d=0;size_t p=0,q=0;while((q=x.first.find(" > ",p))!=string::npos){d++;p=q+3;}fprintf(o,"%6.2f%% %*s%s\n",100*x.second/N,d*2,"",x.first.c_str()+p);}
	fprintf(o,"\n== long frames (over 80 ms)\n");for(size_t i=0,j;i<S.size();i=j){for(j=i;j<S.size()&&S[j].client==S[i].client;j++);double ms=((j<S.size()?S[j].t:S[j-1].t)-S[i].t)*1000;if(ms<80)continue;
		map<string,int> m;for(size_t k=i;k<j;k++)m[chain[k]]++;vector<pair<int,string>> v;for(auto&x:m)v.push_back({x.second,x.first});sort(v.rbegin(),v.rend());fprintf(o,"frame %lu logic %lu at %.1fs: %.0f ms, %zu samples\n",S[i].client,S[i].logic,S[i].t,ms,j-i);for(size_t k=0;k<v.size()&&k<5;k++)fprintf(o,"   %d  %s\n",v[k].first,v[k].second.size()>700?("..."+v[k].second.substr(v[k].second.size()-700)).c_str():v[k].second.c_str());}
	fclose(o);return 0;}
