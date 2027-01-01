"""usage: compare.py profile.txt ...   main-thread milliseconds per rendered frame, by function (inclusive)"""
import re, sys, os
KEYS = '''GameLogic::update
AI::update
Pathfinder::processPathfindQueue
Pathfinder::findClosestPath
Pathfinder::internalFindPath
PathfindCell::putOnSortedOpenList
Pathfinder::checkForMovement
AIUpdateInterface::update
PartitionManager::update
PartitionManager::getClosestObjects
PhysicsBehavior::update
ScriptEngine::update
GameClient::update
W3DDisplay::draw
DX8Wrapper::Draw_Triangles
DX8MeshRendererClass::Flush
SortingRendererClass::Flush
W3DVolumetricShadowManager::renderShadows
RTS3DScene::flushOccludedObjectsIntoStencil
W3DParticleSystemManager::doParticles
W3DInGameUI::draw
FrameRateLimit::wait'''.split('\n')
cols = []
for f in sys.argv[1:]:
    t = open(f, errors='replace').read(); h = t.splitlines()[0:2]; inc = t.split('== inclusive')[1].split('== self')[0]
    pct = {m[2].strip(): float(m[1]) for m in re.finditer(r'^\s*([\d.]+)%\s+(\S.*)$', inc, re.M)}
    rps = float(re.search(r'render ([\d.]+)/s', t)[1]); cols.append((os.path.basename(f)[:-4], 1000 / rps, pct, h))
for n, _, _, h in cols: print(n, '|', h[0].split('|', 1)[1].strip(), '|', h[1])
print(f"{'ms per frame':46}" + ''.join(f'{c[0]:>12}' for c in cols)); print(f"{'whole frame':46}" + ''.join(f'{c[1]:12.1f}' for c in cols))
for k in KEYS: print(f'{k:46}' + ''.join(f'{c[1]*c[2][k]/100:12.1f}' if k in c[2] else f"{'<':>12}" for c in cols))
