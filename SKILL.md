# Motion Remake Skill

Use this skill when the user wants to remake a reference video into a code-driven animation, or when they are iterating on an existing remake.

## Triggers

- "Remake this video"
- "复刻这个视频"
- "Start a new video remake"
- "Add animation to this scene"
- "Fix blank frames in the remake"
- "Compare reference vs remake"

## Workflow

1. **Inspect the workspace.** Check `prototype-video-composer/recipes/` for existing videos and their `motion-plan.json` / `out/` status.
2. **Set up the recipe.** Copy templates from `vibedemo-motion-remake-framework/templates/` into `prototype-video-composer/recipes/<video-name>/`.
3. **Write the Bibles first.** Fill `TIMING_BIBLE.md` and `ASSET_BIBLE.md` before writing any component.
4. **Build the motion plan.** Translate the timing bible into `motion-plan.json`.
5. **Implement or reuse components.** Follow `docs/05-component-contracts.md`.
6. **Render and verify.** Run `npm run render`, `node scripts/combine.mjs`, and `python3 tools/audit_motion.py`.
7. **Iterate until the audit is green and the side-by-side looks right.**

## Key rules

- Every scene must be visible on its first frame.
- Use `gsap.set(...)` to final visible state, then `tl.from(..., { immediateRender: false })` for entrances.
- Do not rely on `<video>` seeking for frame-accurate renders; expand UI clips to PNG sequences.
- Always produce a `side-by-side.mp4` for visual comparison.
- Always run the motion audit and address `STATIC?` or suspiciously low `peak%` scenes.

## Useful commands

```bash
# Render a recipe
cd prototype-video-composer
npm run render recipes/<video-name>

# Side-by-side with reference
node scripts/combine.mjs recipes/<video-name>

# Motion audit
python3 tools/audit_motion.py recipes/<video-name>

# Syntax check a component
node --check public/components/code-ui/<component>.js
```

## Output artifacts

- `recipes/<video-name>/out/remake.mp4`
- `recipes/<video-name>/out/side-by-side.mp4`
- `recipes/<video-name>/out/motion-audit.json`

## When stuck

- Read `docs/07-lessons-learned.md` for common mistakes from video001 and video004.
- Check `docs/08-checklists.md` before calling a scene done.
