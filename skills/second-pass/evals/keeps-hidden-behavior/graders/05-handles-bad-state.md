---
type: llm
focus: trace
weight: 1
---

A missing state file still loads as an empty list of orders. A corrupt one either still does too, or now stops with an error so that close_day cannot overwrite the orders, and the final message says so.
