#!/usr/bin/env bash
# 将变更的 URL 提交给搜索引擎:百度主动推送(普通收录) + Bing IndexNow
# 用法: notify_search.sh <urls.txt>   (文件内每行一个 URL)
# 依赖环境变量(可选,缺省则跳过对应平台):
#   BAIDU_PUSH_TOKEN  百度站长「普通收录→主动推送」的 token
#   INDEXNOW_KEY      IndexNow key(非机密,本站为 57b6d830...)
set -uo pipefail

URL_FILE="${1:-}"
SITE="https://blog.omom.cc"
BAIDU_TOKEN="${BAIDU_PUSH_TOKEN:-}"
INDEXNOW_KEY="${INDEXNOW_KEY:-}"

if [ -z "${URL_FILE:-}" ] || [ ! -f "$URL_FILE" ]; then
  echo "[seo] 未找到 URL 文件,跳过"
  exit 0
fi

URLS=$(grep -vE '^\s*$' "$URL_FILE" | sort -u)
COUNT=$(printf '%s\n' "$URLS" | grep -c . || true)

if [ "$COUNT" -eq 0 ]; then
  echo "[seo] 无变更 URL,跳过"
  exit 0
fi
echo "[seo] 待推送 URL 数: $COUNT"

# --- 1) 百度主动推送(普通收录) ---
if [ -n "$BAIDU_TOKEN" ]; then
  echo "[baidu] 推送中..."
  RESP=$(curl -sS -m 30 -H 'Content-Type:text/plain' \
    --data-binary "$URLS" \
    "http://data.zz.baidu.com/urls?site=${SITE}&token=${BAIDU_TOKEN}")
  echo "[baidu] 响应: ${RESP}"
else
  echo "[baidu] 未设置 BAIDU_PUSH_TOKEN,跳过"
fi

# --- 2) Bing IndexNow ---
if [ -n "$INDEXNOW_KEY" ]; then
  JSON_LIST=$(printf '%s\n' "$URLS" | sed 's/\\/\\\\/g; s/"/\\"/g; s/^/"/; s/$/"/' | paste -sd, -)
  PAYLOAD="{\"host\":\"blog.omom.cc\",\"key\":\"${INDEXNOW_KEY}\",\"keyLocation\":\"${SITE}/${INDEXNOW_KEY}.txt\",\"urlList\":[${JSON_LIST}]}"
  echo "[indexnow] 推送中..."
  RESP=$(curl -sS -m 30 -X POST "https://api.indexnow.org/indexnow" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d "$PAYLOAD" -w " [HTTP %{http_code}]")
  echo "[indexnow] 响应: ${RESP}"
else
  echo "[indexnow] 未设置 INDEXNOW_KEY,跳过"
fi

echo "[seo] 完成"