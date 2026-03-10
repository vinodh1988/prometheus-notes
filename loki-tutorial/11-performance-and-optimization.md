# Chapter 11 - Performance and Query Optimization

## 11.1 Query planning rule of thumb

1. Narrow label selectors first.
2. Then apply line filters.
3. Parse only when needed.
4. Aggregate to reduce output cardinality.

## 11.2 Good vs bad query pattern

Broad and expensive:

```logql
{} |~ "error"
```

Better:

```logql
{cluster="grafana-course", env="lab"} |~ "error"
```

## 11.3 Avoid expensive regex where simple match works

Prefer:

```logql
{env="lab"} |= "timeout"
```

Over:

```logql
{env="lab"} |~ ".*timeout.*"
```

## 11.4 Parsing cost awareness

`| json` on huge stream sets can be heavy. Select narrower streams before parsing.

## 11.5 Cardinality control

Do not introduce ultra-high-cardinality labels (request IDs, user IDs) as stream labels. Keep those values in log line content.

## 11.6 Query troubleshooting

If query is slow:

1. reduce time range
2. tighten selectors
3. remove parser temporarily
4. test each pipeline stage incrementally
