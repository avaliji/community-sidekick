# Connector map · 13 December 2026

Use [live verification](index.md) every time a platform capability matters. This is a lookup aid for the tool names seen during development, never an allowlist or a claim about today’s account. Resolve names in the host, inspect input fields and verify permissions. A capability can be present in beehiiv, absent from MCP, limited to a role or unavailable on this publication. Read [execution](execution.md) before changes.

| Outcome | Check first | Candidate action and boundary |
|---|---|---|
| Find current guidance | list_publications, search_documentation, read_documentation, whats_new | Use targeted product terms and release pages. Avoid trusting a single broad search. |
| Initial community | get_community, get_publication_settings | save_community creates or updates. Confirm active state, optional switches and existing gates. |
| Feed and channels | list_community_channels, get_community_channel | save_community for supported feed settings. save_community_channel for creation or editing. Reuse existing IDs. |
| Approval and grouping | list_custom_fields, list_tags, get_segment_schema, list_segments | save_custom_field defines a field. save_subscriber_tag changes tagged people. save_segment defines a cohort. Check for downstream access and automation changes. |
| Access preview | preview_community_access, check_subscription_access, list_channel_members_by_access | Preview existing targets and inspect actual subscription eligibility. Use only a writer that supports the entire policy. |
| Paid access | list_tiers, get_tier, list_products | save_tier covers tier metadata. Verify price management separately in the dashboard. Product IDs in previews do not imply product writes. |
| Find founding members | list_recommended_community_subscribers, list_post_comments, list_survey_responses | Review eligible subscribers privately. A recommendation is not permission to invite. |
| Invite | list_community_invites | create_community_invite sends in the background. Confirm reminders and recipients. |
| Write or pin | learn_community_authoring, list_community_posts, get_community_post, list_community_post_comments | save_community_post, save_community_post_comment and pin_community_post can have immediate public effects. Check destination and actual author. |
| Schedule | list_community_scheduled_posts, get_community_scheduled_post | schedule_community_post is distinct from schedule_post. cancel_community_scheduled_post is a separate change. |
| Member messaging | list_community_members, get_community_member | send_community_dm is one-to-one. list_community_dms and list_community_dm_messages are private. Use only with specific scope. No assumed group creation. |
| Welcome automation | get_automation_schema, list_automations, get_automation, get_automation_workspace_diff | save_automation, save_automation_trigger and add_automation_step may affect drafts or staging. Confirm email fallback, publish path and sender. |
| Notifications | get_community and current dashboard | save_community_notification_emails affects community settings. Individual preferences still apply. |
| Permissions and reports | list_community_reports, get_community_member | update_community_member_roles replaces role. resolve_community_report dismisses reports. ban_community_member changes account participation. Keep actions distinct. |
| Performance | get_community_metrics, list_community_posts, list_community_post_comments | Read-only comparison. Never substitute newsletter open rate for community engagement. |
| Resources, events, directory, badges, City channels, group chats | Current product guide and actual controls | Search for a current writer for the exact surface. If absent, prepare copy, inputs and the shortest dashboard handoff. Do not repurpose unrelated website or newsletter tools. |

For each recommendation, identify the smallest working path and the one result that would demonstrate success. Never request unnecessary data merely because it is available.
