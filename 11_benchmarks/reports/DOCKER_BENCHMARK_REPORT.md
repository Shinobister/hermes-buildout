# Docker Benchmark Report

Date: 2026-05-11T01:08:04

## docker_ps
- status: PASS
- elapsed: 0.093s
- detail: All 4 containers running: compose-postgres-pgvector-1, compose-redis-cache-1, compose-sandbox-shell-1, compose-validation-runner-1

## redis_ping
- status: PASS
- elapsed: 0.131s
- detail: PONG

## postgres_query
- status: PASS
- elapsed: 0.173s
- detail: ok 
----
  1
(1 row)

## sandbox_uptime
- status: PASS
- elapsed: 0.129s
- detail: 05:08:04 up 26 min,  0 users,  load average: 0.10, 0.03, 0.07

## cross_container_dns
- status: PASS
- elapsed: 0.133s
- detail: redis-cache resolves to 172.28.0.4

## compose_config
- status: PASS
- elapsed: 0.113s
- detail: Compose config valid

## Summary
- Total benchmarks: 6
- Passed: 6
- Failed: 0
- Overall: ✅ ALL PASS