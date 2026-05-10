# Emergency Shutdown

From the project root:

```bash
docker compose -f 01_docker_foundation/compose/docker-compose.yml down
```

If a service is behaving badly:

```bash
docker ps
docker stop <container_id>
```

Do not delete volumes until logs and validation reports are saved.
