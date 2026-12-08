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
  (modes side, vanilla, berserk, phase_walk, hit_and_run when not retreating). Speed =
  walk speed x `swimSpeed`. Without `canSwim`: vanilla, `swimSpeed` scales the vanilla push.
- `entity/BossFloatGoal`: FloatGoal that stays off while chasing; `floats` now only affects idle.
- Removed the velocity boost from `BossEntity`.

## Verify
- [ ] `scripts/archcheck.py`, full `./gradlew build`
- [ ] In-game: Forge 1.20.1 instance, `vergo` with floats false and true, ocean and walled pool
- [ ] `verify-target.sh` on a couple of targets
