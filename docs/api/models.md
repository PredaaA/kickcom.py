# Models

Data classes returned by the API.

## User

::: kickpy.models.user.User

## Channel

::: kickpy.models.channel.Channel

## Stream

::: kickpy.models.stream.Stream

## Category

::: kickpy.models.categories.Category

## LiveStreamV2

Returned by `fetch_livestreams_v2()` and `fetch_user_livestreams()`.

::: kickpy.models.livestreams.LiveStreamV2

::: kickpy.models.livestreams.LiveStreamUser

::: kickpy.models.livestreams.LiveStreamChannel

## LiveStream (deprecated)

Returned by the deprecated v1 `fetch_livestream()` and `fetch_livestreams()`.

::: kickpy.models.livestreams.LiveStream

## LivestreamStats

::: kickpy.models.livestream_stats.LivestreamStats

## Page

Returned by cursor-paginated methods (`fetch_livestreams_v2()`, `fetch_categories()`, `fetch_reward_redemptions()`). Iterate it like a list and pass `next_cursor` back as `cursor` to get the next page.

::: kickpy.models.pagination.Page

## AccessToken

::: kickpy.models.access_token.AccessToken

## TokenIntrospection

::: kickpy.models.access_token.TokenIntrospection

## ChatResponse

::: kickpy.models.chat.ChatResponse

## EventsSubscription

::: kickpy.models.events_subscriptions.EventsSubscription

## EventsSubscriptionCreated

::: kickpy.models.events_subscriptions.EventsSubscriptionCreated

## Channel Rewards

::: kickpy.models.rewards.ChannelReward

::: kickpy.models.rewards.ChannelRewardRedemption

::: kickpy.models.rewards.RedemptionsByReward

::: kickpy.models.rewards.MinimalChannelReward

::: kickpy.models.rewards.RedemptionUser

::: kickpy.models.rewards.FailedRedemption

## KICKs Leaderboard

::: kickpy.models.kicks.KicksLeaderboard

::: kickpy.models.kicks.KicksLeaderboardEntry

## Ads

::: kickpy.models.ads.AdBreak

::: kickpy.models.ads.AdBreakStatus

::: kickpy.models.ads.AdBreakStatusItem

::: kickpy.models.ads.AdBreakLimits
