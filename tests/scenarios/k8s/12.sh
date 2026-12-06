#!/usr/bin/env bash
# Spec for scenario K12 (12-showdown-dns-namespaces). Sourced by tests/scenarios/k8s.sh.
# shellcheck disable=SC2034  # read by tests/scenarios/k8s.sh
NAMESPACES="k-12-dns-app k-12-dns-data"
# shellcheck source=/dev/null
source "$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../kubernetes/scenarios" && pwd)/_lib.sh"

broken() {
  # The failed lookup is quick where upstream DNS answers "no such name" (Errno -2, "Name does not resolve"),
  # but can take several seconds where upstream DNS is slow (Errno -3, "Try again"), as on GitHub's runners.
  # Allow a long curl timeout (in_cluster_http only waits 5 s) and accept either message.
  local code logs found=no
  code="$(in_cluster_pod k-12-dns-app "" curl -s -o /dev/null -w '%{http_code}' --max-time 30 http://showdown/readyz)"
  assert_eq "${code:0:3}" "503" "showdown answers 503 on /readyz (cannot find redis)"
  logs="$(kubectl logs -n k-12-dns-app -l app=showdown --tail=50 2>&1)"
  case "$logs" in *"Name does not resolve"*|*"Try again"*) found=yes ;; esac
  assert_eq "$found" "yes" "the app log shows the name lookup failing (Name does not resolve, or Try again)"
}

fixed() {
  kubectl rollout status deployment/showdown -n k-12-dns-app --timeout=180s >/dev/null 2>&1
  assert_eq "$?" "0" "showdown Deployment rolled out"
  assert_eq "$(in_cluster_http_wait k-12-dns-app http://showdown/readyz 200)" "200" "showdown answers 200 on /readyz"
  local before after
  before="$(in_cluster_pod k-12-dns-app "" curl -s --max-time 5 http://showdown/api/results)"
  in_cluster_pod k-12-dns-app "" curl -s --max-time 5 "http://showdown/api/vote?option=cats" >/dev/null 2>&1
  after="$(in_cluster_pod k-12-dns-app "" curl -s --max-time 5 http://showdown/api/results)"
  assert_contains "$before" '"storage": "redis"' "results come from redis"
  assert_contains "$before" '"cats": 0' "no cat votes yet"
  assert_contains "$after" '"cats": 1' "one vote for cats shows up in /api/results"
}
