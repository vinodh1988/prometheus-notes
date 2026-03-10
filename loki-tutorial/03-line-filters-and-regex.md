# Chapter 3 - Line Filters and Regex

After stream selection, line filters reduce matching lines.

## 3.1 Contains filter

```logql
{env="lab", job="node_exporter"} |= "error"
```

Keeps lines containing `error`.

## 3.2 Does-not-contain filter

```logql
{env="lab", job="node_exporter"} != "debug"
```

Removes lines containing `debug`.

## 3.3 Regex include/exclude

```logql
{env="lab"} |~ "timeout|refused|unreachable"
```

```logql
{env="lab"} !~ "healthcheck|metrics scrape ok"
```

## 3.4 Chaining filters

```logql
{cluster="grafana-course", env="lab"} |= "error" != "test" |~ "db|api"
```

Applied left to right.

## 3.5 Case-insensitive regex

```logql
{env="lab"} |~ "(?i)error"
```

## 3.6 Example troubleshooting query

```logql
{cluster="grafana-course", env="lab", server="node-2"} |~ "(?i)(error|fail|panic|timeout)"
```

Expected use: quickly inspect suspicious lines for one node.
