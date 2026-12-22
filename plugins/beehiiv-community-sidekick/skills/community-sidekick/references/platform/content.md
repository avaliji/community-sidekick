# Content, replays and events

Start with index.md and apply execution.md before changes. Check current releases for “Resource pages”, “video”, “Content Sync”, “scheduling community posts”, “Luma” and “webinars”. Verify each surface separately.

## A replay should lead back to the room

1. Keep existing registration where it works. Verify permission to record and share. Preserve ticket-holder entitlements and agreed confidentiality. For a sensitive session, create a separate permitted resource rather than capturing the room.
2. Check [What & Why’s changelog](https://what-and-why.beehiiv.com/changelog) and the current account for Community → Resources. At review the changelog described closed beta, files, links, collections and access controls. Recheck availability and supported file types. A product announcement, an editor prototype or a video post does not establish video upload to Resources.
3. When enabled, create a page called Replay Library. Add a session item with a useful outcome as its title, a short description, the recording or permissioned host link and relevant downloads. Confirm page and item access before publishing. Use discussions on the item where available. Otherwise link one corresponding discussion thread in both directions. Avoid duplicate conversations. Warn about possible publish notifications.
4. Without Resources, use a dedicated channel with a pinned index and one post per session. If direct video is offered in the Community composer, check uploader permissions and use that path. Otherwise use a protected external host. An unlisted link can be forwarded. Test the underlying file outside the intended account before selling exclusivity. If no secure path exists, defer the paid archive and share a permitted preview.
5. Check the target as a paying member and as an outsider. The follow-up email links to the library or its replacement. “The replay’s up. Jump to the worked example, then show us what changed when you tried it.” Use actual timestamps only.

**Connector boundary.** The [MCP guide](https://www.beehiiv.com/support/article/42007397825687-using-the-beehiiv-mcp-with-your-community) describes beta resource page actions. Check for a dedicated operation in the connected account before offering implementation. Inspect learn_community_authoring and save_community_post. The observed embed choices included a web post, poll, survey, podcast, episode and community post. A video file was not one of those attachment types. Generic file uploads, site page editors and content-page access previews do not prove a Resources writer. If missing, draft titles, copy, links and access settings, then hand off only the UI steps.

## Connect existing editorial work

In [Community → Configure → Content Sync](https://www.beehiiv.com/support/article/42004182494103-syncing-your-newsletter-and-podcast-content-into-your-community), check the destination channel, new-post sync and historical import separately. The guide covers web-published newsletter issues and future beehiiv-hosted podcast episodes. Email-only sends cannot be synced as web posts. A historical newsletter backfill does not imply a podcast backfill. Avoid publishing a private newsletter on the open web to unlock an embed.

- For an email-only issue, publish a permitted discussion question in the room and link it from the email.
- For an externally hosted podcast, make an episode thread with a player or link the audience can access. For a back catalogue start with a curated index.
- Check the live schema for sync_posts_enabled and sync_comments_enabled. Do not infer that podcast sync, destination selection or backfill can be configured from those switches. Look for duplicate auto-created posts before adding another. Verify who can read synced content and comments on both surfaces.
- For a premium episode, check media rights and playback as eligible and ineligible listeners. A link in a paid channel does not protect the player elsewhere.

## Host an event or lend the calendar

The [Events guide](https://www.beehiiv.com/support/article/42004420712599-setting-up-the-events-tab-in-your-community) describes two mutually exclusive sources under Community → Events. Choose Your beehiiv webinars for automatically listed published webinars, soonest first, or A Luma calendar for a public calendar. Verify the option for this account before recommending a switch. A member can host and cover arrangements while the publisher promotes it. Use the member-led meetup guide in ../library/meetups.md for copy and costs.

- Public calendar path — In Luma, select the calendar → Calendar Settings → Embed. In Community → Events paste the full calendar embed, save and enable Show Events. Verify a future event and the actual RSVP destination as a member. A single-event embed is different.
- One event or private listing — a gated announcement with a registration link may suffice. If the underlying page is public, do not promise private registration. Keep the address private until confirmed when appropriate. If the host uses another system, link to it. No migration needed.
- A webinar as a product, a Community Events tab listing, an RSVP and a recording are distinct. Check the current dashboard before promising native webinar listings. An events_source value in a read schema is insufficient. If no writer is available, the publisher connects the calendar and Sidekick prepares the announcement.
- For a registrants-only discussion, use the verified registration system to populate an event-specific subscriber tag or field, gate the channel, and handle cancellations. For multiple simultaneous events avoid overwriting a single field. See access.md and the [official walkthrough](https://product.beehiiv.com/p/community-access). Test registered, canceled and unrelated accounts. Membership and registration consent are distinct.

## Publish, schedule and verify

Read [posting and pinning](https://www.beehiiv.com/support/article/42005581144087-creating-pinning-and-managing-community-posts) and [scheduling](https://www.beehiiv.com/support/article/44462426905879-scheduling-community-posts). Inspect learn_community_authoring before formatting. Check feed mode, channel ID, role, embed eligibility and the supported representation for mentions. A literal @name may only be text. Never promise a push notification. For a wide mention, confirm intended reach and time.

- save_community_post and save_community_post_comment may be immediately visible. Use actual returned IDs and current editor syntax. Do not post to test formatting. A newsletter draft is separate from a community post.
- schedule_community_post requires a future time. Confirm the publisher’s zone, use an explicit offset and re-read scheduled time. The guide describes one-off scheduling, not repeating posts or scheduled DMs. For a series, draft dates and copy, then schedule individually only within authorization. A cancellation is separate from an edit.
- Check list_community_scheduled_posts or get_community_scheduled_post, then the published destination when due. Verify a link and actual status before saying it went live. Failed posts may not alert the author. Investigate changed roles, channel access and attachment eligibility before retrying.
