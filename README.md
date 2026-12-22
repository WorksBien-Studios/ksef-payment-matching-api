# KSeF Payment Matching API

Match a single bank transfer to invoices covered by multiple Polish KSeF collective identifiers. Use the proposed allocation to review partial payments and outstanding balances before posting to accounts receivable.

**[Subscribe on RapidAPI](https://rapidapi.com/WorksBienStudiosInc/api/match-ksef-group-payments/pricing)** · [Product guide](https://apis.worksbienstudios.com/ksef-payment-matching/) · [GraphQL schema](https://apis.worksbienstudios.com/ksef-payment-matching/ksef-payment-matching.graphql) · [Polski](GUIDE.PL.md)

Live requests require a paid RapidAPI subscription. The Pro plan includes 1,000 checks at USD 19 per month. See [current limits and overage rates](https://rapidapi.com/WorksBienStudiosInc/api/match-ksef-group-payments/pricing) before sending requests.

## How do you split one PLN 100 payment across four invoices?

Each invoice starts with PLN 100 due. Your ERP supplies the split. The API checks it and returns a proposal.

| Group | Invoice | Applied | Still due |
| --- | --- | ---: | ---: |
| 1 | 1 | PLN 10 | PLN 90 |
| 1 | 2 | PLN 20 | PLN 80 |
| 2 | 3 | PLN 30 | PLN 70 |
| 2 | 4 | PLN 40 | PLN 60 |
| **Total** | | **PLN 100** | **PLN 300** |

`PROPOSE` means the allocation is ready for review. In the example, `differenceMinor` is `"0"` and `outstandingMinor` is `"30000"` grosze. Your software controls posting.

[View the GraphQL request](request.json) · [Inspect the sample response](response.json)

## Make your first request

1. [Choose a plan](https://rapidapi.com/WorksBienStudiosInc/api/match-ksef-group-payments/pricing) and get your app key from the [RapidAPI playground](https://rapidapi.com/WorksBienStudiosInc/api/match-ksef-group-payments/playground).
2. Set `RAPIDAPI_KEY` in your server environment. Keep the key out of browser code, commits and public issues.
3. From the repository root, choose **one** example. Each live example sends the same synthetic request for one payment check. Repeated calls count toward usage.

### cURL

```sh
test -n "$RAPIDAPI_KEY" && \
printf 'X-RapidAPI-Key: %s\n' "$RAPIDAPI_KEY" | \
curl --fail-with-body --silent --show-error --max-time 30 \
  --url 'https://match-ksef-group-payments.p.rapidapi.com/' \
  --header @- \
  --header 'X-RapidAPI-Host: match-ksef-group-payments.p.rapidapi.com' \
  --header 'Content-Type: application/json' \
  --data-binary @request.json
```

### Python, Node.js or Postman

| Client | Run one paid request |
| --- | --- |
| [Python 3.9+](client.py) | `python3 client.py --send` |
| [Node.js 22+](client.mjs) | `node client.mjs --send` |
| [Postman collection](RapidAPI.postman_collection.json) | Import the JSON, set a private local `RAPIDAPI_KEY` environment variable and select **Send**. |

Python and Node.js use only built-in libraries. Omit `--send` to view the saved response without making a request. The live clients print the `data.checkGroupReceipt` object.

## Working with KSeF collective identifiers

1. Resolve each *identyfikator zbiorczy* locally. Give each group and invoice a temporary number. Reuse the same invoice number across groups so overlaps can be detected.
2. Send amounts in minor units as strings. For PLN 100, use `"10000"`. Include each open balance and the amount you intend to apply.
3. Check `outcome` and `exceptions` before reading `proposals`. If the same invoice appears in two groups, `OVERLAP` flags the conflict and there is no proposal.

Send one transfer, up to 20 groups and 500 entries within 64 KiB. Keep real invoice identifiers, bank details, customer data and KSeF credentials in your system. The service has no bank access and makes no ledger entries.

## Troubleshooting

- **401 or 403** — Check the app key, host and subscription for this specific API.
- **429** — Check the rate and plan limits before retrying.
- **HTTP 200 with GraphQL errors** — Inspect `errors` before consuming `data`. Compare your variables with the [schema](https://apis.worksbienstudios.com/ksef-payment-matching/ksef-payment-matching.graphql).

This repository contains client examples and synthetic data only. The hosted service and its implementation remain proprietary.

[WorksBien API directory](https://apis.worksbienstudios.com/) · [EU Customs PID API](https://github.com/WorksBien-Studios/eu-customs-pid-api) · [German Intrastat Export Check API](https://github.com/WorksBien-Studios/intrastat-export-check-api)
