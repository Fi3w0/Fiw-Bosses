# Issue #4: swimming bosses don't chase

Status: fix built, waiting for Fi3w0's in-game test (Prism instance "FIW Bosses issue 4", Forge 1.20.1).

## Cause
`BossEntity.tickFluidHandling` multiplied the boss's velocity by up to `swimSpeed` every tick (cap
`speed * swimSpeed`, about 11 blocks/s for the reporter's boss). Steering in water only adds ~0.007
per tick, so momentum won: straight lines, bouncing off walls. Bosses also only had ground
navigation, so nothing made them swim up or down to a target. Same code in all six `common-*`.

## Fix (decided with Fi3w0)
- `entity/SwimMoveControl`: in water/lava with `canSwim`, steers velocity in 3D toward the path
  node or the target (at the target's height), turns the boss, chases directly when the path ends
  (modes side, vanilla, berserk, phase_walk, hit_and_run when not retreating) while it can see
  the target; out of sight it follows the path nodes at their own height (aiming at the target's
  height made it bob above seabed nodes forever, found in Fi3w0's first test). Speed is
  player-relative (Fi3w0's pick after "atomic speed" in test 2): 0.11 b/t x (speed / 0.3) x
  swimSpeed. Without `canSwim`: vanilla, `swimSpeed` scales the vanilla push.
- `entity/BossFloatGoal`: FloatGoal that stays off while chasing; `floats` now only affects idle.
- Removed the velocity boost from `BossEntity`.

## Verify
- [x] `scripts/archcheck.py`, full `./gradlew build` (13 jars, core tests)
- [x] Source parity: only API renames differ between versions
- [x] In-game (Fi3w0, Forge 1.20.1): swim chase works, speed OK; earthquake, doom_mark, bone_cage work
- [ ] `verify-target.sh` on a couple of targets

## Also in 1.3.3
New abilities earthquake, doom_mark, bone_cage (written by Opus subagents, registered and
documented by the main session). QA: `qa_swim`, `qa_new_abilities` in examples/qa and bosses.cjs.
