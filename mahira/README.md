# Mahira AI Social Automation

Focused Instagram workflow for **@mahirasol.ai** built as an extension to Bamania's Cine AI.

## Brand defaults
- Timezone: Asia/Kolkata
- Language: Hindi + English
- Target: profile visits, saves, shares and follows
- Daily content target: two posts, using a mix of image, Reel and Story formats
- Content pillars: Indian fashion, beauty/product storytelling, seasonal and culturally relevant trends
- Identity: use the account owner's approved Mahira master identity reference. Do not substitute a style/product reference for the face reference. Preserve identity as closely as the image tool permits; never promise exact 100% identity.

## Workflow
1. Choose a relevant content idea and record its source/trend rationale.
2. Generate a concept, visual prompt and format-specific hook.
3. Generate the image/video using the approved master identity reference when applicable.
4. Produce a Hindi-English caption, CTA and relevant hashtags.
5. Validate asset type, aspect ratio, caption and AI/product-claim disclosures.
6. Select a posting slot from fresh Metricool Best Time data in Asia/Kolkata.
7. Schedule through the connected Metricool brand only when a real media asset URL or attached media file is available.
8. Read back scheduled posts and record their Metricool planner URLs.
9. Review reach, profile visits, follows, saves and shares; calculate profile-visit rate as profile visits / reach.

## Publishing guardrails
- Instagram images/carousels require at least one image; Reels require a video; Stories require image or video.
- Never schedule placeholder media, fabricated URLs, or assets that have not been generated.
- Do not claim a post is published unless Metricool confirms it.
- Keep API tokens in environment variables or a secret manager. Never commit secrets.
- Only make factual product/beauty claims supported by the supplied product information.
- The account owner's standing full-auto authorization applies, but technical validation and valid media remain mandatory.

## Current integration status
The connected Metricool brand was previously read successfully:
- Brand ID: `9177724`
- Instagram: `mahirasol.ai`
- Timezone: `Asia/Kolkata`

This confirms brand settings access, not end-to-end image generation or publishing. The existing Metricool connector can schedule posts when valid media is supplied. Image/video generation and secure media hosting still need to be wired and tested as a complete pipeline.

## Next implementation milestones
- Add a persistent content/job database and asset storage.
- Add a provider adapter for image/video generation using the approved reference asset.
- Add Metricool scheduling/read-back adapter and retry/idempotency handling.
- Replace legacy demo API-key authentication before exposing the dashboard publicly.
- Add analytics ingestion and weekly optimization.
- Add automated tests for media validation, scheduling payloads and failure recovery.
