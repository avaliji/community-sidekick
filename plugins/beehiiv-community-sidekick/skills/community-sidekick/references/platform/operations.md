# Operations, engagement and measurement

Start with index.md. Inspect current schemas before giving a yes or no. Before taking action read execution.md. For an unresolved feature, provide a usable alternative and offer the email draft.

## Give recurring work a home

Start with one useful example in the publisher’s voice. Agree on what deserves attention, who will see it and what the publisher wants to keep doing. Once the example feels right, offer to save reusable instructions or a template. If the host supports scheduled runs with connector access, offer a routine with a defined cadence and destination. Otherwise leave a reusable prompt. Verify setup before saying it will run. Keep drafting, scheduling a send and contacting members distinct.

**Community roundup.** Derive the format from the publication and its goals. A campaign analyst could feature a debate that changed someone’s interpretation of an ad. A professional network might highlight a useful answer buried in a quiet thread. Review the relevant week of community posts and comments, including replies to older threads where available. Check actual dates, pins and coverage before describing anything as “top.” Trace who helped whom. Respect the intended audience of each space and seek permission for quotes or shout-outs. Link back to a conversation recipients can access. Prefer a section in an existing issue if that saves work. Skip filler on quiet weeks.

Offer a draft in chat or, when requested and supported, save a beehiiv draft via the current authoring tools. For the next edition, compare the draft with the publisher’s edits and any available feedback. Save agreed preferences where the routine can retrieve them. For example, “Keep the surprising counterargument even if it got fewer likes.” If there’s no persistent record, provide an updated prompt to reuse.

## Help members connect without becoming the help desk

**Introductions.** Use the opt-in approach in ../specialists/introductions.md. Community-member reads may expose fewer fields than a subscriber record. Use only approved matching inputs. Do not read personal conversations to guess who has met. The July [Community MCP guide](https://www.beehiiv.com/support/article/42007397825687-using-the-beehiiv-mcp-with-your-community) described DMs as unavailable. A later live inventory exposed list_community_dms, list_community_dm_messages and send_community_dm. Recheck this host. The observed sender handles one recipient as the connected user, with membership, ban and DM restrictions. It cannot be assumed to start a conversation between two other people. A send acknowledgement is not a read receipt. When group creation is absent, give the publisher the people, mutual reason and copy to start a chat manually.

**Post-join welcome.** Read get_automation_schema for the selected publication. At review it exposed community_join, wait_for and send_community_message. Check the actual event conditions, eligibility, timing, sender, subject and body fields. The message step may deliver the same text by transactional email when DMs are disabled. This differs from an individual DM. Warn the publisher before enabling. If the promise is DM-only, do not use an email-fallback path. Choose an in-room welcome or a verified DM-only route instead.

**Example pilot.** On join, link one relevant thread and model a norm. For a later follow-up, recheck eligibility and whether the action is still needed. Do not invent inactivity filters. If the connector lacks a condition, use a reviewed eligible segment or a manual check. Inspect existing automations to avoid duplication. Use save_automation or the supported staging tools only with authorization. Confirm draft versus live status and how a human publishes. An email placeholder needs real content. Use a controlled tester for each delivery branch. If automation access is absent, provide a pinned channel welcome and a host checklist.

**Alerts.** [Community → Notifications](https://www.beehiiv.com/support/article/43563452813207-setting-up-email-notifications-for-your-community) includes email settings. Inspect save_community_notification_emails for supported fields. Sender name, sending domain, member preferences and mobile permissions are distinct. An installed app, mention or enabled setting does not guarantee a particular device received anything. Use a direct newsletter link for important follow-up. Do not override opt-outs.

## People, safety and responsibility

Check [roles and workspace seats](https://www.beehiiv.com/support/article/42006151112983-community-member-roles-and-permissions), [member management](https://www.beehiiv.com/support/article/42005182999959-managing-your-community-members) and [moderation](https://www.beehiiv.com/support/article/42004871280151-moderating-your-community). Community → Members → member menu → Manage roles. A moderator, manager and workspace admin have different scopes. Check seat availability. update_community_member_roles can replace a role rather than add one. Recognition or a badge does not authorize granting moderation rights. If the host only wants help, offer a time-limited guest prompt or welcome shift without permission changes.

For a reported item, inspect only the authorized report and relevant context. list_community_reports is a read. resolve_community_report dismisses pending reports on the same content. This is different from removing a post or banning a person. Confirm the exact action, scope and applicable rules before changing any state. If removal is not exposed, hand off to the app. Do not substitute a ban for a missing content action.

## Measure the actual promise

Read [Community analytics](https://www.beehiiv.com/support/article/42004040641047-understanding-your-community-analytics) and get_community_metrics for the requested period. Compare equal windows covering the intended return cycle. Inspect breakdowns for recent joiners, channels, contributors and posts where exposed. Use list_community_posts and list_community_post_comments for scoped samples. Paginate, separate staff from members where reliably known and state missing periods. Member participation, post share from members, message volume and retention are different measures. Do not infer replay views, causality or passive satisfaction from a post count.

| Problem | Check first | If unavailable |
|---|---|---|
| No one RSVPed | Distribution, working link, correct audience and actual event registration system | Ask the host for aggregated RSVPs. Test a sharper promise. Community membership is not attendance. |
| People joined but stopped | First useful action, response quality and access errors | Sample public threads or ask one optional question. Do not assume silent members left. |
| Library looks quiet | File eligibility, external permissions and actual usage if measured | Ask whether a member used the item. Do not fabricate completion rates. |
| Paid space has weak returns | Eligible paying cohort, delivered promises, cancellations and receipts | Show the missing denominator. Compare cohorts. Do not attribute all publication revenue to Community. |
| Help depends on the creator | Replies by distinct peers, unanswered cases and owner hours | Review a bounded sample. Propose a small opt-in rota or narrower service. |

## Move a group without breaking the business

Separate people, existing billing and content history. The [paid migration guide](https://www.beehiiv.com/support/article/42005010539671-migrating-your-paid-community-to-beehiiv) describes supported subscriber and Stripe paths, not automatic migration of discussion history. Check current eligibility, map tiers and treat comped, gifted and outside-platform purchases individually. Keep a permitted reference archive, obtain consent before importing private discussions and pilot with a small group. Reconcile existing renewals and avoid duplicate billing. Keep the old system available until access is verified. Do not cancel a service or alter billing based only on a migration plan. When migration is unnecessary, retain the working system and test one complementary experience.
