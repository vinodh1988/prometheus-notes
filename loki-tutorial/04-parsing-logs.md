# Chapter 4 - Parsing Logs (json, logfmt, regex, pattern)

Parsing turns unstructured log lines into fields you can filter/aggregate.

## 4.1 JSON parser

```logql
{env="lab"} |= "{" | json
```

Filter on parsed fields:

```logql
{env="lab"} | json | level="error"
```

## 4.2 logfmt parser

For logs like: `level=info msg="started" duration=120ms`

```logql
{env="lab"} | logfmt | level="error"
```

## 4.3 regex parser

```logql
{env="lab"} | regexp "status=(?P<status>[0-9]{3}) duration=(?P<duration_ms>[0-9]+)ms"
```

Captures become extracted labels/fields.

## 4.4 pattern parser

Readable parser for common structured text:

```logql
{env="lab"} | pattern "<ts> <level> <component> msg=<msg> status=<status>"
```

## 4.5 Parse failures (`__error__`)

When parsing fails, Loki adds `__error__`.

Show failed parses:

```logql
{env="lab"} | json | __error__ != ""
```

Show only successful parses:

```logql
{env="lab"} | json | __error__ = ""
```

## 4.6 Practical parsing workflow

1. Start with label selector.
2. Add parser (`json` or `logfmt`).
3. Check `__error__`.
4. Filter on parsed fields.
