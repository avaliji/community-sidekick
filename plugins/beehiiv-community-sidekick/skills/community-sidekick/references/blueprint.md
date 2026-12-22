# Deliver a Community Blueprint

## Review before sharing

Treat the entire file as visible to anyone who receives it. A lock is illustrative. All roles, source data, printed pages and hidden panels travel together. Use only shareable examples, generic roles, public links without queries or fragments and public brand assets. Leave out inbox excerpts, reader names, private links, internal IDs, confidential metrics, protected articles and notes. Review every field including unlocked roles. Use a public, metadata-free logo or omit it. A private conversation can guide the idea without appearing in the file.

The renderer replaces locked post content with a generic access preview and rejects extra fields and some common identifiers. It cannot recognize every sensitive phrase. Inspect the final standalone HTML, its embedded data, all roles and print view before delivery. If a fact is unsafe to include, remove it from the source and regenerate. Never hide it with CSS.

## Choose the lightest useful format

Give the publisher the decision, the reason and a useful next step directly in chat. A complete plan can live in the conversation. Show a specific moment in a member’s day. Use the publisher’s language. Make the larger opportunity visible without reading out every internal consideration. A short access table, draft welcome message or simple flow can clarify a choice. Leave it out if prose is clearer. Keep headings sparse. Respond to the current question without recapping the entire session every turn.

When the publisher asks for a visual walkthrough or HTML, or switching roles, exploring channels or changing costs will materially improve understanding, create one interactive HTML companion. Keep the main idea in the reply. A static strategy request alone does not need a file. Do not default to a PDF, slide deck or second export. For an explicit PDF request create a separate paginated design and inspect every page. Never pass a browser printout off as a designed document.

For a single idea, show one realistic member interaction. One promise, a little context, one realistic member interaction, a question that changes the design and a manageable test. If the idea fits in a chat message, leave it there. For access decisions, a switchable role preview may earn its place. Avoid turning a simple idea into a full mockup just because the template exists. Never interrupt brainstorming to offer an export.

## Preserve strategic depth

 Read the relevant model, engagement, monetization and launch guidance alongside architecture.md. Reuse the consultation. Identify an important idea they did not ask for, such as how a partner's insight improves the archive, gives the newsletter a new reason to return and earns repeat participation. Label any new offer or experiment as a proposal. Distinguish known facts from assumptions and questions. Keep the operational work within capacity and compare adoption, economics and reversal criteria. If migration is relevant, preserve promised access and explain verified payment continuity. Never turn a hypothetical churn calculation into a prediction.

## Co-branding

Use only the correct confirmed publication. When available, inspect and call beehiiv MCP derive_brand_spec for its web identity. Cross-check get_publication for the publication name and logo, get_community for the existing room, and relevant theme data when needed. Verify asset ownership, mapping and contrast. Use a creator logo in the renderer only as a trusted, local PNG/JPEG/WebP from that publisher. Never fetch arbitrary member links or include private tokens, member information, remote scripts or tracking. Use the publisher's own typography when safely available locally. Use only authentic, verified logo files. Never recreate a wordmark with styled text or substitute a lookalike. Without an official beehiiv asset, leave it out of the masthead. Plain attribution in the footer is sufficient. For missing publisher assets use the publication name, native typography and a restrained accent. Do not invent people, publications or communities. Use role labels and clearly marked proposed names. For explicitly fictional cases use the supplied scenario and no real publisher reads.

## Editorial direction

Lead with one member promise and one decision, then show the actual proposed experience. No colored columns, numbered sections, metric tiles, decorative eyebrows or dense dashboards. Let the community mockup illustrate the product. Put details behind clear headings, keep upgrade copy specific and respect paid boundaries. Sample content should sound like this publisher and show a member doing something useful. No simulated testimonials. Design for quiet members too. Don't copy the mockup's implied controls into product claims. Distinguish a concept from an account screenshot.

## Render only when HTML is appropriate

Inside this skill the renderer is ../blueprint/render.py relative to this guide. Create a UTF-8 JSON file with this exact structure. Every value below is a description to replace. Use plain text, no Markdown. Include one role per distinct journey, primary role first. Give each role two or three working destinations. Place restricted destinations behind safe previews. Keep the first screen short.

```
{
 "brand":"Publication name","name":"Community name","by":"publisher name","accent":"#223344","identity":"Sample identity or verified brand source, briefly",
 "title":"Specific promise, under 10 words","decision":"1–2 sentences on what to do now and why",
 "roles":[{"role":"short role name","benefit":"what this person gets","spaces":[{"name":"channel name","locked":false,"headline":"specific example post","body":"short sample content, ideally under 45 words","action":"CTA label","after":"what appears next in this local preview, no real transaction"}]}],
 "sections":[{"heading":"plain heading","rows":[["short lead","concrete detail, under 55 words"]]}],
 "sources":[["source name","https://verified.example/path"]]
}
```

Use 4–6 sections with 2–4 rows each. Cover the evidence, onboarding with exact welcome copy, access including excluded groups, rituals and culture, new commercial opportunities, owner/time, and a staged launch with actual draft copy, measures and stop conditions. Preserve meaningful supplied data. For an existing two-platform consolidation case optionally include "costs":{"currency":"EUR","current":number,"options":[["plan",number]],"transition":number,"basis":"itemized annual assumptions including caveats"} with actual numeric values. Replace EUR with the publisher’s confirmed ISO 4217 code. Use one currency throughout. If currencies differ or are unknown, omit the calculator and clarify before comparing. When plan totals are known but transition fees are uncertain, include the calculator with transition set to zero and clearly explain that this is an adjustable baseline. Avoid introducing numerical churn scenarios unless asked. Omit costs for unverified figures. Use "sources":[] if none. Supply a local logo via --logo path if available. Run python3 render.py input.json output.html. Verify all roles and content, links, print and mobile behavior before handing over. If execution is unavailable provide an equivalent inline, accessible mockup with a concise plan. Do not send or publish.
