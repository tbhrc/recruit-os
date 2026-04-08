recruit-os/
  apps/
    web/                 # Next.js recruiter/admin app
    worker/              # background workers / workflows
    api/                 # optional separate API if not using Next fullstack
  packages/
    db/                  # Prisma schema, migrations, seed
    types/               # shared schemas/types
    ai/                  # AI task wrappers, prompts, schema validation
    workflow/            # state machine + orchestration logic
    integrations/        # Manatal, M365, job boards
    ui/                  # shared UI components
    config/              # lint, tsconfig, env schemas
  docs/
    brd/
    architecture/
    decisions/           # ADRs
  infra/
    docker/
    terraform/           # if needed later
  tests/
