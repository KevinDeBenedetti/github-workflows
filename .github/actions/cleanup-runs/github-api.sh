# shellcheck shell=bash
# GitHub REST helpers, sourced by check-bot-commits.sh, cleanup-deployments.sh,
# cleanup-runs.sh, propagate-release.sh and update-body.sh. No action relies on
# another action's folder, so each of those folders holds this same file: edit
# one copy, then copy it over the others; scripts/check-workflow-consistency.py
# fails while they differ.
#
# The token travels in a header file, never on a command line, and only over
# TLS: check the API root with api_root_url before the first request.

# api_root_url NAME URL: prints URL without its trailing /, or fails unless it
# is an https:// URL; NAME is the setting the error names.
api_root_url() {
  case "$2" in
    https://[!/]*) printf '%s' "${2%/}" ;;
    *)
      echo "::error::$1 must be an https:// URL, not '$2'" >&2
      exit 1
      ;;
  esac
}

# api RESPONSE AUTH [curl args...]: sends the request with the header file
# AUTH and prints the HTTP status; the body, error answers included, lands in
# RESPONSE. Set `accept` for another media type. When GitHub cannot be reached
# the status is 000 and RESPONSE holds curl's error as the message.
api() {
  local response="$1" auth="$2" status
  shift 2
  if status="$(curl -sS --retry 3 --retry-delay 2 --max-time 60 \
    -H @"$auth" \
    -H "Accept: ${accept:-application/vnd.github+json}" \
    -H 'X-GitHub-Api-Version: 2022-11-28' \
    -o "$response" -w '%{http_code}' "$@" 2> "$response.curl")"; then
    rm -f "$response.curl"
    printf '%s' "$status"
    return 0
  fi
  jq -n --rawfile error "$response.curl" \
    '{message: ("GitHub could not be reached (" + ($error | gsub("\\s+$"; "")) + ")")}' > "$response"
  rm -f "$response.curl"
  printf '000'
}

# message RESPONSE: GitHub's message, its errors joined, on one line and
# stripped of '::' so it cannot start a workflow command.
message() {
  local text
  text="$(jq -r '.message? // (.errors? // [] | map(.message) | join("; ")) // empty' "$1" 2> /dev/null || true)"
  text="${text//$'\n'/ }"
  printf '%s' "${text//::/: :}"
}

# list RESPONSE AUTH URL ITEMS FIELDS OUT PAGES: FIELDS (jq) of each element of
# ITEMS (jq: `.` for a bare array), page after page of URL, 100 a page, one
# JSON value per line appended to OUT; PAGES pages at most. Returns 0 once a
# page comes back short, 3 when it stopped after PAGES full pages (there may
# be more), 1 on an answer other than 200 or a 200 that is not a list: its
# status in list_status, its body (or the message "an unreadable page") in
# RESPONSE. Callers run it left of `||`, where errexit is off: each failure
# below returns by hand.
list() {
  local response="$1" auth="$2" url="$3" items="$4" fields="$5" out="$6" pages="$7" page=1 sep='?' count
  [[ "$url" != *\?* ]] || sep='&'
  while ((page <= pages)); do
    list_status="$(api "$response" "$auth" "${url}${sep}per_page=100&page=${page}")"
    [[ "$list_status" == 200 ]] || return 1
    if ! count="$(jq -e "${items} | if type == \"array\" then length else error end" "$response" 2> /dev/null)" ||
      ! jq -c "${items}[] | ${fields}" "$response" >> "$out" 2> /dev/null; then
      echo '{"message":"an unreadable page"}' > "$response"
      return 1
    fi
    ((count == 100)) || return 0
    page=$((page + 1))
  done
  return 3
}
