// Stand-in for the MFC header of the same name. The game's .rc files only need
// the plain Windows resource definitions, so MFC does not have to be installed.
#include <winres.h>
#ifndef IDC_STATIC
#define IDC_STATIC (-1)
#endif
