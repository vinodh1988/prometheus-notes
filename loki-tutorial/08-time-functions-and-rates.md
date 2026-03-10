# Chapter 8 - Time Functions and Rates

## 8.1 Window selection

Window size controls smoothness vs sensitivity.

- `[1m]` fast but noisy
- `[5m]` balanced
- `[15m]` smoother and stable

## 8.2 Compare short vs long windows

```logql
sum(rate({env="lab"} |= "error" [1m]))
```

```logql
sum(rate({env="lab"} |= "error" [15m]))
```

## 8.3 Burst detection query

```logql
sum(rate({env="lab"} |= "error" [1m]))
-
sum(rate({env="lab"} |= "error" [15m]))
```

Positive value suggests a short-term spike.

## 8.4 Offset for period comparison

```logql
sum(rate({env="lab"}[5m])) - sum(rate({env="lab"}[5m] offset 1h))
```

Use this to compare current traffic vs one hour ago.

## 8.5 Avoiding false conclusions

Always consider:

1. ingestion delays
2. label changes during deploys
3. too-small windows on low-volume logs
