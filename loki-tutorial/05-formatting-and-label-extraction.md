# Chapter 5 - Formatting and Label Extraction

## 5.1 `line_format` for cleaner output

```logql
{env="lab"} | json | line_format "server={{.server}} level={{.level}} msg={{.msg}}"
```

Good for Explore readability.

## 5.2 `label_format` to create/transform labels

```logql
{env="lab"} | json | label_format severity="{{.level}}"
```

Now `severity` can be used in downstream grouping.

## 5.3 Keep only relevant fields in output

```logql
{env="lab"} | json | line_format "{{.ts}} {{.level}} {{.path}} status={{.status}}"
```

## 5.4 Convert parsed values for metrics

For numeric unwrap later:

```logql
{env="lab"} | json | unwrap duration_ms
```

If field is non-numeric, line gets parse error for unwrap stage.

## 5.5 Enriching logs for triage

```logql
{cluster="grafana-course", env="lab"} | json | line_format "{{.server}} {{.component}} {{.level}} {{.message}}"
```

This helps incident analysis by reducing noisy fields.
