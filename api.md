# Shared Types

```python
from clearstreet.types import APIError, BaseResponse, ResponseMetadata
```

# V1

Types:

```python
from clearstreet.types import SecurityType, SortDirection
```

## Accounts

Types:

```python
from clearstreet.types.v1 import (
    Account,
    AccountBalances,
    AccountBalancesSma,
    AccountBalancesSod,
    AccountHolderEntityKind,
    AccountList,
    AccountSettings,
    AccountStatus,
    AccountSubtype,
    AccountType,
    AccountWithPersonalDetails,
    ActivityState,
    ActivityType,
    Address,
    MarginDetails,
    MarginDetailsUsage,
    MarginMultiplier,
    MarginSession,
    MarginSessionDetails,
    MarginTopContributor,
    MarginType,
    NonTradeActivity,
    NonTradeActivityList,
    PortfolioHistoryResponse,
    PortfolioHistorySegment,
    PredictionMarketBalances,
    RiskSettings,
    RiskSettingsUpdate,
    UpdateAccountSettingsRequest,
    AccountGetAccountBalancesResponse,
    AccountGetAccountByIDResponse,
    AccountGetAccountsResponse,
    AccountGetNonTradeActivitiesResponse,
    AccountGetPortfolioHistoryResponse,
    AccountPatchAccountByIDResponse,
)
```

Methods:

- <code title="get /v1/accounts/{account_id}/balances">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">get_account_balances</a>(account_id, \*\*<a href="src/clearstreet/types/v1/account_get_account_balances_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/account_get_account_balances_response.py">AccountGetAccountBalancesResponse</a></code>
- <code title="get /v1/accounts/{account_id}">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">get_account_by_id</a>(account_id) -> <a href="./src/clearstreet/types/v1/account_get_account_by_id_response.py">AccountGetAccountByIDResponse</a></code>
- <code title="get /v1/accounts">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">get_accounts</a>(\*\*<a href="src/clearstreet/types/v1/account_get_accounts_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/account_get_accounts_response.py">AccountGetAccountsResponse</a></code>
- <code title="get /v1/accounts/{account_id}/non-trade-activities">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">get_non_trade_activities</a>(account_id, \*\*<a href="src/clearstreet/types/v1/account_get_non_trade_activities_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/account_get_non_trade_activities_response.py">AccountGetNonTradeActivitiesResponse</a></code>
- <code title="get /v1/accounts/{account_id}/portfolio-history">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">get_portfolio_history</a>(account_id, \*\*<a href="src/clearstreet/types/v1/account_get_portfolio_history_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/account_get_portfolio_history_response.py">AccountGetPortfolioHistoryResponse</a></code>
- <code title="patch /v1/accounts/{account_id}">client.v1.accounts.<a href="./src/clearstreet/resources/v1/accounts.py">patch_account_by_id</a>(account_id, \*\*<a href="src/clearstreet/types/v1/account_patch_account_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/account_patch_account_by_id_response.py">AccountPatchAccountByIDResponse</a></code>

## APIVersion

Types:

```python
from clearstreet.types.v1 import Version, APIVersionGetVersionResponse
```

Methods:

- <code title="get /v1/version">client.v1.api_version.<a href="./src/clearstreet/resources/v1/api_version.py">get_version</a>() -> <a href="./src/clearstreet/types/v1/api_version_get_version_response.py">APIVersionGetVersionResponse</a></code>

## Calendar

Types:

```python
from clearstreet.types.v1 import (
    ClockDetail,
    DayType,
    EconomicEvent,
    EconomicEventImpact,
    EconomicEventList,
    EconomicEventUnit,
    MarketHoursDetail,
    MarketHoursDetailList,
    MarketSessionType,
    MarketStatus,
    MarketType,
    SessionSchedule,
    TradingSessions,
    CalendarGetClockResponse,
    CalendarGetEconomicEventsCalendarResponse,
    CalendarGetMarketHoursCalendarResponse,
)
```

Methods:

- <code title="get /v1/clock">client.v1.calendar.<a href="./src/clearstreet/resources/v1/calendar.py">get_clock</a>() -> <a href="./src/clearstreet/types/v1/calendar_get_clock_response.py">CalendarGetClockResponse</a></code>
- <code title="get /v1/calendars/economic-events">client.v1.calendar.<a href="./src/clearstreet/resources/v1/calendar.py">get_economic_events_calendar</a>(\*\*<a href="src/clearstreet/types/v1/calendar_get_economic_events_calendar_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/calendar_get_economic_events_calendar_response.py">CalendarGetEconomicEventsCalendarResponse</a></code>
- <code title="get /v1/calendars/market-hours">client.v1.calendar.<a href="./src/clearstreet/resources/v1/calendar.py">get_market_hours_calendar</a>(\*\*<a href="src/clearstreet/types/v1/calendar_get_market_hours_calendar_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/calendar_get_market_hours_calendar_response.py">CalendarGetMarketHoursCalendarResponse</a></code>

## InstrumentData

Types:

```python
from clearstreet.types.v1 import (
    AllEventsEventType,
    AnalystDistribution,
    AnalystRating,
    FiscalPeriodType,
    FiscalQuarter,
    InstrumentAllEventsData,
    InstrumentAnalystConsensus,
    InstrumentBalanceSheetStatement,
    InstrumentBalanceSheetStatementList,
    InstrumentCashFlowStatement,
    InstrumentCashFlowStatementList,
    InstrumentDividendEvent,
    InstrumentEarnings,
    InstrumentEarningsTranscript,
    InstrumentEarningsTranscriptList,
    InstrumentEventEnvelope,
    InstrumentEventIpoItem,
    InstrumentEventsByDate,
    InstrumentEventsData,
    InstrumentFundamentals,
    InstrumentIncomeStatement,
    InstrumentIncomeStatementList,
    InstrumentIpoEvent,
    InstrumentSplitEvent,
    PriceTarget,
    ReportTime,
    InstrumentDataGetAllInstrumentEventsResponse,
    InstrumentDataGetInstrumentAnalystConsensusResponse,
    InstrumentDataGetInstrumentBalanceSheetStatementsResponse,
    InstrumentDataGetInstrumentCashFlowStatementsResponse,
    InstrumentDataGetInstrumentEarningsTranscriptsResponse,
    InstrumentDataGetInstrumentEventsResponse,
    InstrumentDataGetInstrumentFundamentalsResponse,
    InstrumentDataGetInstrumentIncomeStatementsResponse,
)
```

Methods:

- <code title="get /v1/instruments/events">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_all_instrument_events</a>(\*\*<a href="src/clearstreet/types/v1/instrument_data_get_all_instrument_events_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_all_instrument_events_response.py">InstrumentDataGetAllInstrumentEventsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/analyst-reporting">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_analyst_consensus</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_analyst_consensus_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_analyst_consensus_response.py">InstrumentDataGetInstrumentAnalystConsensusResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/balance-sheets">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_balance_sheet_statements</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_balance_sheet_statements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_balance_sheet_statements_response.py">InstrumentDataGetInstrumentBalanceSheetStatementsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/cash-flow-statements">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_cash_flow_statements</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_cash_flow_statements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_cash_flow_statements_response.py">InstrumentDataGetInstrumentCashFlowStatementsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/earnings-transcripts">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_earnings_transcripts</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_earnings_transcripts_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_earnings_transcripts_response.py">InstrumentDataGetInstrumentEarningsTranscriptsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/events">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_events</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_events_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_events_response.py">InstrumentDataGetInstrumentEventsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/fundamentals">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_fundamentals</a>(instrument_id) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_fundamentals_response.py">InstrumentDataGetInstrumentFundamentalsResponse</a></code>
- <code title="get /v1/instruments/{instrument_id}/income-statements">client.v1.instrument_data.<a href="./src/clearstreet/resources/v1/instrument_data/instrument_data.py">get_instrument_income_statements</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_data_get_instrument_income_statements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data_get_instrument_income_statements_response.py">InstrumentDataGetInstrumentIncomeStatementsResponse</a></code>

### MarketData

Types:

```python
from clearstreet.types.v1.instrument_data import (
    DailySummary,
    DailySummaryList,
    MarketDataSnapshot,
    MarketDataSnapshotList,
    SnapshotGreeks,
    SnapshotLastTrade,
    SnapshotQuote,
    SnapshotSession,
    MarketDataGetDailySummariesResponse,
    MarketDataGetSnapshotsResponse,
)
```

Methods:

- <code title="get /v1/market-data/daily-summary">client.v1.instrument_data.market_data.<a href="./src/clearstreet/resources/v1/instrument_data/market_data.py">get_daily_summaries</a>(\*\*<a href="src/clearstreet/types/v1/instrument_data/market_data_get_daily_summaries_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data/market_data_get_daily_summaries_response.py">MarketDataGetDailySummariesResponse</a></code>
- <code title="get /v1/market-data/snapshot">client.v1.instrument_data.market_data.<a href="./src/clearstreet/resources/v1/instrument_data/market_data.py">get_snapshots</a>(\*\*<a href="src/clearstreet/types/v1/instrument_data/market_data_get_snapshots_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data/market_data_get_snapshots_response.py">MarketDataGetSnapshotsResponse</a></code>

### News

Types:

```python
from clearstreet.types.v1.instrument_data import (
    NewsInstrument,
    NewsItem,
    NewsItemList,
    NewsType,
    NewsGetNewsResponse,
)
```

Methods:

- <code title="get /v1/news">client.v1.instrument_data.news.<a href="./src/clearstreet/resources/v1/instrument_data/news.py">get_news</a>(\*\*<a href="src/clearstreet/types/v1/instrument_data/news_get_news_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_data/news_get_news_response.py">NewsGetNewsResponse</a></code>

## Instruments

Types:

```python
from clearstreet.types.v1 import (
    ContractType,
    ExerciseStyle,
    Instrument,
    InstrumentCore,
    InstrumentCoreList,
    ListingType,
    NotShortableReason,
    OptionExpiryDate,
    OptionsContract,
    OptionsContractList,
    PayoutType,
    PredictionCategories,
    PredictionEvent,
    PredictionEventStatus,
    PredictionEvents,
    PredictionMarket,
    PredictionMarketOutcome,
    PredictionMarketStatus,
    PredictionMarketSummary,
    PredictionMarkets,
    PredictionSeries,
    PredictionSeriesFrequency,
    PredictionSeriesList,
    ShortableAttribute,
    StrikeType,
    TickRule,
    InstrumentGetInstrumentByIDResponse,
    InstrumentGetInstrumentsResponse,
    InstrumentGetOptionContractsResponse,
    InstrumentGetPredictionCategoriesResponse,
    InstrumentGetPredictionEventsResponse,
    InstrumentGetPredictionMarketsResponse,
    InstrumentGetPredictionSeriesResponse,
    InstrumentSearchInstrumentsResponse,
)
```

Methods:

- <code title="get /v1/instruments/{instrument_id}">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_instrument_by_id</a>(instrument_id, \*\*<a href="src/clearstreet/types/v1/instrument_get_instrument_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_instrument_by_id_response.py">InstrumentGetInstrumentByIDResponse</a></code>
- <code title="get /v1/instruments">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_instruments</a>(\*\*<a href="src/clearstreet/types/v1/instrument_get_instruments_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_instruments_response.py">InstrumentGetInstrumentsResponse</a></code>
- <code title="get /v1/instruments/options/contracts">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_option_contracts</a>(\*\*<a href="src/clearstreet/types/v1/instrument_get_option_contracts_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_option_contracts_response.py">InstrumentGetOptionContractsResponse</a></code>
- <code title="get /v1/instruments/predictions/categories">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_prediction_categories</a>() -> <a href="./src/clearstreet/types/v1/instrument_get_prediction_categories_response.py">InstrumentGetPredictionCategoriesResponse</a></code>
- <code title="get /v1/instruments/predictions/events">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_prediction_events</a>(\*\*<a href="src/clearstreet/types/v1/instrument_get_prediction_events_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_prediction_events_response.py">InstrumentGetPredictionEventsResponse</a></code>
- <code title="get /v1/instruments/predictions/markets">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_prediction_markets</a>(\*\*<a href="src/clearstreet/types/v1/instrument_get_prediction_markets_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_prediction_markets_response.py">InstrumentGetPredictionMarketsResponse</a></code>
- <code title="get /v1/instruments/predictions/series">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">get_prediction_series</a>(\*\*<a href="src/clearstreet/types/v1/instrument_get_prediction_series_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_get_prediction_series_response.py">InstrumentGetPredictionSeriesResponse</a></code>
- <code title="get /v1/instruments/search">client.v1.instruments.<a href="./src/clearstreet/resources/v1/instruments.py">search_instruments</a>(\*\*<a href="src/clearstreet/types/v1/instrument_search_instruments_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/instrument_search_instruments_response.py">InstrumentSearchInstrumentsResponse</a></code>

## Locates

Types:

```python
from clearstreet.types.v1 import (
    Locate,
    LocateList,
    LocateRate,
    LocateRateResult,
    LocateRateResultList,
    LocateStatus,
    LocateGetLocateByIDResponse,
    LocateGetLocateRateByIDResponse,
    LocateGetLocateRatesResponse,
    LocateGetLocatesResponse,
)
```

Methods:

- <code title="get /v1/accounts/{account_id}/locates/{id}">client.v1.locates.<a href="./src/clearstreet/resources/v1/locates.py">get_locate_by_id</a>(id, \*, account_id) -> <a href="./src/clearstreet/types/v1/locate_get_locate_by_id_response.py">LocateGetLocateByIDResponse</a></code>
- <code title="get /v1/locates/rates/{instrument_id}">client.v1.locates.<a href="./src/clearstreet/resources/v1/locates.py">get_locate_rate_by_id</a>(instrument_id) -> <a href="./src/clearstreet/types/v1/locate_get_locate_rate_by_id_response.py">LocateGetLocateRateByIDResponse</a></code>
- <code title="get /v1/locates/rates">client.v1.locates.<a href="./src/clearstreet/resources/v1/locates.py">get_locate_rates</a>(\*\*<a href="src/clearstreet/types/v1/locate_get_locate_rates_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/locate_get_locate_rates_response.py">LocateGetLocateRatesResponse</a></code>
- <code title="get /v1/accounts/{account_id}/locates">client.v1.locates.<a href="./src/clearstreet/resources/v1/locates.py">get_locates</a>(account_id, \*\*<a href="src/clearstreet/types/v1/locate_get_locates_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/locate_get_locates_response.py">LocateGetLocatesResponse</a></code>

## OmniAI

Types:

```python
from clearstreet.types.v1 import (
    ActionButton,
    Capability,
    ChartPayload,
    ChartPoint,
    ChartSeries,
    ContentPartChartPayload,
    ContentPartCustomPayload,
    ContentPartStructuredActionPayload,
    ContentPartSuggestedActionsPayload,
    ContentPartTextPayload,
    ContentPartThinkingPayload,
    ContentPartUiPayload,
    DataChart,
    EntitlementAgreementKey,
    EntitlementCode,
    OpenChartAction,
    OpenEntitlementConsentAction,
    OpenScreenerAction,
    PrefillCancelOrderAction,
    PrefillCancelOrderRequest,
    PrefillModifyOrderAction,
    PrefillModifyOrderRequest,
    PrefillNewMultilegOrderAction,
    PrefillNewMultilegOrderRequest,
    PrefillNewOrderAction,
    PrefillNewOrderRequest,
    PrefillOrderAction,
    PromptButtonAction,
    StructuredAction,
    StructuredActionButtonAction,
    SuggestedActionsPayload,
    UiNode,
    UiPayload,
    UiStatus,
)
```

### Entitlements

Types:

```python
from clearstreet.types.v1.omni_ai import (
    CreateEntitlementsRequest,
    DeleteEntitlementResponse,
    EntitlementAgreementResource,
    EntitlementAgreementResourceList,
    EntitlementResource,
    EntitlementResourceList,
    EntitlementStatusResource,
    EntitlementStatusResourceList,
    OptOutEntitlementsRequest,
    EntitlementCreateEntitlementsResponse,
    EntitlementDeleteEntitlementResponse,
    EntitlementGetEntitlementAgreementsResponse,
    EntitlementGetEntitlementStatusResponse,
    EntitlementGetEntitlementsResponse,
    EntitlementOptOutEntitlementsResponse,
)
```

Methods:

- <code title="post /v1/omni-ai/entitlements">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">create_entitlements</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/entitlement_create_entitlements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_create_entitlements_response.py">EntitlementCreateEntitlementsResponse</a></code>
- <code title="delete /v1/omni-ai/entitlements/{entitlement_id}">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">delete_entitlement</a>(entitlement_id) -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_delete_entitlement_response.py">EntitlementDeleteEntitlementResponse</a></code>
- <code title="get /v1/omni-ai/entitlement-agreements">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">get_entitlement_agreements</a>() -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_get_entitlement_agreements_response.py">EntitlementGetEntitlementAgreementsResponse</a></code>
- <code title="get /v1/omni-ai/entitlement-status">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">get_entitlement_status</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/entitlement_get_entitlement_status_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_get_entitlement_status_response.py">EntitlementGetEntitlementStatusResponse</a></code>
- <code title="get /v1/omni-ai/entitlements">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">get_entitlements</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/entitlement_get_entitlements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_get_entitlements_response.py">EntitlementGetEntitlementsResponse</a></code>
- <code title="post /v1/omni-ai/entitlements/opt-out">client.v1.omni_ai.entitlements.<a href="./src/clearstreet/resources/v1/omni_ai/entitlements.py">opt_out_entitlements</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/entitlement_opt_out_entitlements_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/entitlement_opt_out_entitlements_response.py">EntitlementOptOutEntitlementsResponse</a></code>

### Messages

Types:

```python
from clearstreet.types.v1.omni_ai import (
    CreateFeedbackRequest,
    CreateFeedbackResponse,
    MessageGetMessageByIDResponse,
    MessageSubmitFeedbackResponse,
)
```

Methods:

- <code title="get /v1/omni-ai/messages/{message_id}">client.v1.omni_ai.messages.<a href="./src/clearstreet/resources/v1/omni_ai/messages.py">get_message_by_id</a>(message_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/message_get_message_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/message_get_message_by_id_response.py">MessageGetMessageByIDResponse</a></code>
- <code title="post /v1/omni-ai/messages/{message_id}/feedback">client.v1.omni_ai.messages.<a href="./src/clearstreet/resources/v1/omni_ai/messages.py">submit_feedback</a>(message_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/message_submit_feedback_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/message_submit_feedback_response.py">MessageSubmitFeedbackResponse</a></code>

### Responses

Types:

```python
from clearstreet.types.v1.omni_ai import (
    CancelResponsePayload,
    ErrorStatus,
    Response,
    ResponseContent,
    ResponseContentPart,
    ResponseStatus,
    ResponseCancelResponseResponse,
    ResponseGetResponseByIDResponse,
)
```

Methods:

- <code title="delete /v1/omni-ai/responses/{response_id}">client.v1.omni_ai.responses.<a href="./src/clearstreet/resources/v1/omni_ai/responses.py">cancel_response</a>(response_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/response_cancel_response_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/response_cancel_response_response.py">ResponseCancelResponseResponse</a></code>
- <code title="get /v1/omni-ai/responses/{response_id}">client.v1.omni_ai.responses.<a href="./src/clearstreet/resources/v1/omni_ai/responses.py">get_response_by_id</a>(response_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/response_get_response_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/response_get_response_by_id_response.py">ResponseGetResponseByIDResponse</a></code>

### Threads

Types:

```python
from clearstreet.types.v1.omni_ai import (
    ContextItem,
    ConversationMode,
    CreateMessageRequest,
    CreateMessageResponse,
    CreateThreadRequest,
    CreateThreadResponse,
    DeepInsightsTarget,
    DeepInsightsTargetType,
    Message,
    MessageContent,
    MessageContentPart,
    MessageList,
    MessageOutcome,
    MessageRole,
    Thread,
    ThreadList,
    TurnContext,
    ThreadCreateMessageResponse,
    ThreadCreateThreadResponse,
    ThreadGetMessagesResponse,
    ThreadGetThreadByIDResponse,
    ThreadGetThreadResponseResponse,
    ThreadGetThreadsResponse,
)
```

Methods:

- <code title="post /v1/omni-ai/threads/{thread_id}/messages">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">create_message</a>(thread_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/thread_create_message_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_create_message_response.py">ThreadCreateMessageResponse</a></code>
- <code title="post /v1/omni-ai/threads">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">create_thread</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/thread_create_thread_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_create_thread_response.py">ThreadCreateThreadResponse</a></code>
- <code title="get /v1/omni-ai/threads/{thread_id}/messages">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">get_messages</a>(thread_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/thread_get_messages_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_get_messages_response.py">ThreadGetMessagesResponse</a></code>
- <code title="get /v1/omni-ai/threads/{thread_id}">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">get_thread_by_id</a>(thread_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/thread_get_thread_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_get_thread_by_id_response.py">ThreadGetThreadByIDResponse</a></code>
- <code title="get /v1/omni-ai/threads/{thread_id}/response">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">get_thread_response</a>(thread_id, \*\*<a href="src/clearstreet/types/v1/omni_ai/thread_get_thread_response_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_get_thread_response_response.py">ThreadGetThreadResponseResponse</a></code>
- <code title="get /v1/omni-ai/threads">client.v1.omni_ai.threads.<a href="./src/clearstreet/resources/v1/omni_ai/threads.py">get_threads</a>(\*\*<a href="src/clearstreet/types/v1/omni_ai/thread_get_threads_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_ai/thread_get_threads_response.py">ThreadGetThreadsResponse</a></code>

## OmniFeed

Types:

```python
from clearstreet.types.v1 import (
    FeedEvent,
    FeedEventType,
    FeedItem,
    FeedItemKind,
    FeedItemMetric,
    FeedMetricType,
    FeedPage,
    PostFeedEventRequest,
    OmniFeedGetFeedResponse,
)
```

Methods:

- <code title="get /v1/omni-ai/feed">client.v1.omni_feed.<a href="./src/clearstreet/resources/v1/omni_feed.py">get_feed</a>(\*\*<a href="src/clearstreet/types/v1/omni_feed_get_feed_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/omni_feed_get_feed_response.py">OmniFeedGetFeedResponse</a></code>
- <code title="post /v1/omni-ai/feed/events">client.v1.omni_feed.<a href="./src/clearstreet/resources/v1/omni_feed.py">post_feed_event</a>(\*\*<a href="src/clearstreet/types/v1/omni_feed_post_feed_event_params.py">params</a>) -> None</code>

## Orders

Types:

```python
from clearstreet.types.v1 import (
    ContingentOrderResponse,
    EventContractExecution,
    EventContractOrder,
    EventContractSide,
    Execution,
    ExecutionLeg,
    ExecutionList,
    Fees,
    InstrumentIDOrSymbol,
    NewOrderMultilegLegRequest,
    NewOrderMultilegRequest,
    NewOrderOcoRequest,
    NewOrderOtoRequest,
    NewOrderRequest,
    OcoResponse,
    Order,
    OrderLeg,
    OrderList,
    OrderPreview,
    OrderPreviewAmount,
    OrderPreviewDelta,
    OrderPreviewEntry,
    OrderPreviewEntryList,
    OrderPreviewError,
    OrderPreviewMarginDetails,
    OrderPreviewOutcome,
    OrderPreviewPosition,
    OrderStatus,
    OrderStrategy,
    OrderSubmissionRequest,
    OrderType,
    OtoResponse,
    ReplaceOrderRequest,
    RequestOrderType,
    RequestPositionEffect,
    RequestTimeInForce,
    SecurityIdentifier,
    Side,
    TimeInForce,
    TrailingOffsetType,
    OrderCancelAllOpenOrdersResponse,
    OrderCancelOpenOrderResponse,
    OrderGetExecutionsResponse,
    OrderGetOrderByIDResponse,
    OrderGetOrdersResponse,
    OrderPreviewOrdersResponse,
    OrderReplaceOrderResponse,
    OrderSubmitOrdersResponse,
)
```

Methods:

- <code title="delete /v1/accounts/{account_id}/orders">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">cancel_all_open_orders</a>(account_id, \*\*<a href="src/clearstreet/types/v1/order_cancel_all_open_orders_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_cancel_all_open_orders_response.py">OrderCancelAllOpenOrdersResponse</a></code>
- <code title="delete /v1/accounts/{account_id}/orders/{order_id}">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">cancel_open_order</a>(order_id, \*, account_id) -> <a href="./src/clearstreet/types/v1/order_cancel_open_order_response.py">OrderCancelOpenOrderResponse</a></code>
- <code title="get /v1/accounts/{account_id}/executions">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">get_executions</a>(account_id, \*\*<a href="src/clearstreet/types/v1/order_get_executions_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_get_executions_response.py">OrderGetExecutionsResponse</a></code>
- <code title="get /v1/accounts/{account_id}/orders/{order_id}">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">get_order_by_id</a>(order_id, \*, account_id) -> <a href="./src/clearstreet/types/v1/order_get_order_by_id_response.py">OrderGetOrderByIDResponse</a></code>
- <code title="get /v1/accounts/{account_id}/orders">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">get_orders</a>(account_id, \*\*<a href="src/clearstreet/types/v1/order_get_orders_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_get_orders_response.py">OrderGetOrdersResponse</a></code>
- <code title="post /v1/accounts/{account_id}/orders/preview">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">preview_orders</a>(account_id, \*\*<a href="src/clearstreet/types/v1/order_preview_orders_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_preview_orders_response.py">OrderPreviewOrdersResponse</a></code>
- <code title="patch /v1/accounts/{account_id}/orders/{order_id}">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">replace_order</a>(order_id, \*, account_id, \*\*<a href="src/clearstreet/types/v1/order_replace_order_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_replace_order_response.py">OrderReplaceOrderResponse</a></code>
- <code title="post /v1/accounts/{account_id}/orders">client.v1.orders.<a href="./src/clearstreet/resources/v1/orders.py">submit_orders</a>(account_id, \*\*<a href="src/clearstreet/types/v1/order_submit_orders_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/order_submit_orders_response.py">OrderSubmitOrdersResponse</a></code>

## Positions

Types:

```python
from clearstreet.types.v1 import (
    ClosePositionRequest,
    Position,
    PositionInstruction,
    PositionInstructionList,
    PositionInstructionRejection,
    PositionInstructionStatus,
    PositionInstructionSubmissionRequest,
    PositionInstructionType,
    PositionList,
    PositionType,
    PositionCancelPositionInstructionResponse,
    PositionClosePositionResponse,
    PositionClosePositionsResponse,
    PositionGetPositionInstructionsResponse,
    PositionGetPositionsResponse,
    PositionSubmitPositionInstructionsResponse,
)
```

Methods:

- <code title="delete /v1/accounts/{account_id}/positions/instructions/{instruction_id}">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">cancel_position_instruction</a>(instruction_id, \*, account_id) -> <a href="./src/clearstreet/types/v1/position_cancel_position_instruction_response.py">PositionCancelPositionInstructionResponse</a></code>
- <code title="delete /v1/accounts/{account_id}/positions/{instrument_id}">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">close_position</a>(instrument_id, \*, account_id, \*\*<a href="src/clearstreet/types/v1/position_close_position_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/position_close_position_response.py">PositionClosePositionResponse</a></code>
- <code title="delete /v1/accounts/{account_id}/positions">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">close_positions</a>(account_id, \*\*<a href="src/clearstreet/types/v1/position_close_positions_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/position_close_positions_response.py">PositionClosePositionsResponse</a></code>
- <code title="get /v1/accounts/{account_id}/positions/instructions">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">get_position_instructions</a>(account_id, \*\*<a href="src/clearstreet/types/v1/position_get_position_instructions_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/position_get_position_instructions_response.py">PositionGetPositionInstructionsResponse</a></code>
- <code title="get /v1/accounts/{account_id}/positions">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">get_positions</a>(account_id, \*\*<a href="src/clearstreet/types/v1/position_get_positions_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/position_get_positions_response.py">PositionGetPositionsResponse</a></code>
- <code title="post /v1/accounts/{account_id}/positions/instructions">client.v1.positions.<a href="./src/clearstreet/resources/v1/positions.py">submit_position_instructions</a>(account_id, \*\*<a href="src/clearstreet/types/v1/position_submit_position_instructions_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/position_submit_position_instructions_response.py">PositionSubmitPositionInstructionsResponse</a></code>

## PrivateMarkets

Types:

```python
from clearstreet.types.v1 import (
    ChargedBy,
    CompanyCategory,
    CompanyCitation,
    CompanyCustomer,
    CompanyDetail,
    CompanyDocumentPreview,
    CompanyDocumentRelation,
    CompanyDocumentResource,
    CompanyDocumentType,
    CompanyHeadquarters,
    CompanyLegalEntity,
    CompanyMetricPoint,
    CompanyMetricSeries,
    CompanyNarrativeSection,
    CompanyPerson,
    CompanyPersonRole,
    CompanyProfileResource,
    CompanySocialLink,
    CompanySocialType,
    FeeFrequency,
    FeeType,
    MetricFrequency,
    MetricKey,
    SpvDetail,
    SpvFeeTermResource,
    PrivateMarketGetCompanyByIDResponse,
    PrivateMarketGetSpvByIDResponse,
)
```

Methods:

- <code title="get /v1/private-markets/companies/{company_id}">client.v1.private_markets.<a href="./src/clearstreet/resources/v1/private_markets/private_markets.py">get_company_by_id</a>(company_id, \*\*<a href="src/clearstreet/types/v1/private_market_get_company_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_market_get_company_by_id_response.py">PrivateMarketGetCompanyByIDResponse</a></code>
- <code title="get /v1/private-markets/spvs/{spv_id}">client.v1.private_markets.<a href="./src/clearstreet/resources/v1/private_markets/private_markets.py">get_spv_by_id</a>(spv_id, \*\*<a href="src/clearstreet/types/v1/private_market_get_spv_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_market_get_spv_by_id_response.py">PrivateMarketGetSpvByIDResponse</a></code>

### Iois

Types:

```python
from clearstreet.types.v1.private_markets import (
    CreateIoiRequest,
    IoiCompanyResource,
    IoiListingResource,
    IoiListingResourceList,
    IoiOfferingResource,
    IoiResource,
    NdaAcceptanceRequest,
    NdaAcceptanceResource,
    UpdateIoiRequest,
    IoisCreateIoiResponse,
    IoisGetIoisResponse,
    IoisUpdateIoiResponse,
)
```

Methods:

- <code title="post /v1/private-markets/iois">client.v1.private_markets.iois.<a href="./src/clearstreet/resources/v1/private_markets/iois.py">create_ioi</a>(\*\*<a href="src/clearstreet/types/v1/private_markets/iois_create_ioi_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_markets/iois_create_ioi_response.py">IoisCreateIoiResponse</a></code>
- <code title="delete /v1/private-markets/iois/{ioi_id}">client.v1.private_markets.iois.<a href="./src/clearstreet/resources/v1/private_markets/iois.py">delete_ioi</a>(ioi_id, \*\*<a href="src/clearstreet/types/v1/private_markets/iois_delete_ioi_params.py">params</a>) -> None</code>
- <code title="get /v1/private-markets/iois">client.v1.private_markets.iois.<a href="./src/clearstreet/resources/v1/private_markets/iois.py">get_iois</a>(\*\*<a href="src/clearstreet/types/v1/private_markets/iois_get_iois_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_markets/iois_get_iois_response.py">IoisGetIoisResponse</a></code>
- <code title="patch /v1/private-markets/iois/{ioi_id}">client.v1.private_markets.iois.<a href="./src/clearstreet/resources/v1/private_markets/iois.py">update_ioi</a>(ioi_id, \*\*<a href="src/clearstreet/types/v1/private_markets/iois_update_ioi_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_markets/iois_update_ioi_response.py">IoisUpdateIoiResponse</a></code>

### Offerings

Types:

```python
from clearstreet.types.v1.private_markets import (
    Currency,
    MetricUnit,
    MetricValueType,
    NdaAgreementResource,
    OfferingCard,
    OfferingCardList,
    OfferingClass,
    OfferingCompany,
    OfferingDetail,
    OfferingDocumentResource,
    OfferingDocumentType,
    OfferingHighlight,
    OfferingKeyRisk,
    OfferingParticipantResource,
    OfferingSpv,
    ParticipantRole,
    SpvStatus,
    ValuationBasis,
    OfferingGetOfferingByIDResponse,
    OfferingGetOfferingsResponse,
)
```

Methods:

- <code title="get /v1/private-markets/offerings/{offering_id}">client.v1.private_markets.offerings.<a href="./src/clearstreet/resources/v1/private_markets/offerings.py">get_offering_by_id</a>(offering_id, \*\*<a href="src/clearstreet/types/v1/private_markets/offering_get_offering_by_id_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_markets/offering_get_offering_by_id_response.py">OfferingGetOfferingByIDResponse</a></code>
- <code title="get /v1/private-markets/offerings">client.v1.private_markets.offerings.<a href="./src/clearstreet/resources/v1/private_markets/offerings.py">get_offerings</a>(\*\*<a href="src/clearstreet/types/v1/private_markets/offering_get_offerings_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/private_markets/offering_get_offerings_response.py">OfferingGetOfferingsResponse</a></code>

## Screener

Types:

```python
from clearstreet.types.v1 import (
    Catalog,
    Combination,
    CreateScreenerRequest,
    Enums,
    FieldColumns,
    FieldKind,
    FieldLookback,
    FieldPeriod,
    FieldRef,
    FieldType,
    FilterOpSpec,
    FilterOperator,
    FilterValue,
    Modifier,
    ModifierArg,
    ModifierDef,
    ModifierOp,
    OperatorArg,
    Pagination,
    PaginationParams,
    PatchScreenerRequest,
    Rules,
    ScreenerColumn,
    ScreenerEntry,
    ScreenerEntryList,
    ScreenerRow,
    ScreenerRowList,
    ScreenerSearchRequest,
    SearchFilter,
    SortSpec,
    Variable,
    VariableDef,
    ScreenerCreateScreenerResponse,
    ScreenerGetScreenerByIDResponse,
    ScreenerGetScreenerCatalogResponse,
    ScreenerGetScreenersResponse,
    ScreenerPatchScreenerResponse,
    ScreenerReplaceScreenerResponse,
    ScreenerSearchScreenerResponse,
)
```

Methods:

- <code title="post /v1/saved-screeners">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">create_screener</a>(\*\*<a href="src/clearstreet/types/v1/screener_create_screener_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/screener_create_screener_response.py">ScreenerCreateScreenerResponse</a></code>
- <code title="delete /v1/saved-screeners/{screener_id}">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">delete_screener</a>(screener_id) -> None</code>
- <code title="get /v1/saved-screeners/{screener_id}">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">get_screener_by_id</a>(screener_id) -> <a href="./src/clearstreet/types/v1/screener_get_screener_by_id_response.py">ScreenerGetScreenerByIDResponse</a></code>
- <code title="get /v1/screener/catalog">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">get_screener_catalog</a>() -> <a href="./src/clearstreet/types/v1/screener_get_screener_catalog_response.py">ScreenerGetScreenerCatalogResponse</a></code>
- <code title="get /v1/saved-screeners">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">get_screeners</a>() -> <a href="./src/clearstreet/types/v1/screener_get_screeners_response.py">ScreenerGetScreenersResponse</a></code>
- <code title="patch /v1/saved-screeners/{screener_id}">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">patch_screener</a>(screener_id, \*\*<a href="src/clearstreet/types/v1/screener_patch_screener_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/screener_patch_screener_response.py">ScreenerPatchScreenerResponse</a></code>
- <code title="put /v1/saved-screeners/{screener_id}">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">replace_screener</a>(screener_id, \*\*<a href="src/clearstreet/types/v1/screener_replace_screener_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/screener_replace_screener_response.py">ScreenerReplaceScreenerResponse</a></code>
- <code title="post /v1/screener">client.v1.screener.<a href="./src/clearstreet/resources/v1/screener.py">search_screener</a>(\*\*<a href="src/clearstreet/types/v1/screener_search_screener_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/screener_search_screener_response.py">ScreenerSearchScreenerResponse</a></code>

## Watchlist

Types:

```python
from clearstreet.types.v1 import (
    AddWatchlistItemData,
    AddWatchlistItemRequest,
    CreateWatchlistRequest,
    WatchlistDetail,
    WatchlistEntry,
    WatchlistEntryList,
    WatchlistItemEntry,
    WatchlistAddWatchlistItemResponse,
    WatchlistCreateWatchlistResponse,
    WatchlistDeleteWatchlistResponse,
    WatchlistDeleteWatchlistItemResponse,
    WatchlistGetWatchlistByIDResponse,
    WatchlistGetWatchlistsResponse,
)
```

Methods:

- <code title="post /v1/watchlists/{watchlist_id}/items">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">add_watchlist_item</a>(watchlist_id, \*\*<a href="src/clearstreet/types/v1/watchlist_add_watchlist_item_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/watchlist_add_watchlist_item_response.py">WatchlistAddWatchlistItemResponse</a></code>
- <code title="post /v1/watchlists">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">create_watchlist</a>(\*\*<a href="src/clearstreet/types/v1/watchlist_create_watchlist_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/watchlist_create_watchlist_response.py">WatchlistCreateWatchlistResponse</a></code>
- <code title="delete /v1/watchlists/{watchlist_id}">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">delete_watchlist</a>(watchlist_id) -> <a href="./src/clearstreet/types/v1/watchlist_delete_watchlist_response.py">WatchlistDeleteWatchlistResponse</a></code>
- <code title="delete /v1/watchlists/{watchlist_id}/items/{item_id}">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">delete_watchlist_item</a>(item_id, \*, watchlist_id) -> <a href="./src/clearstreet/types/v1/watchlist_delete_watchlist_item_response.py">WatchlistDeleteWatchlistItemResponse</a></code>
- <code title="get /v1/watchlists/{watchlist_id}">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">get_watchlist_by_id</a>(watchlist_id) -> <a href="./src/clearstreet/types/v1/watchlist_get_watchlist_by_id_response.py">WatchlistGetWatchlistByIDResponse</a></code>
- <code title="get /v1/watchlists">client.v1.watchlist.<a href="./src/clearstreet/resources/v1/watchlist.py">get_watchlists</a>(\*\*<a href="src/clearstreet/types/v1/watchlist_get_watchlists_params.py">params</a>) -> <a href="./src/clearstreet/types/v1/watchlist_get_watchlists_response.py">WatchlistGetWatchlistsResponse</a></code>
