resource "aws_ecs_task_definition" "notify" {
  family                   = "notify-svc"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = 512
  memory                   = 1024
  task_role_arn            = var.task_role_arn
  execution_role_arn       = "arn:aws:iam::111122223333:role/ecs-task-execution"

  container_definitions = jsonencode([{
    name         = "app"
    image        = "111122223333.dkr.ecr.us-east-1.amazonaws.com/notify-svc:${var.image_tag}"
    portMappings = [{ containerPort = 8080 }]
    environment = [
      { name = "LOG_LEVEL", value = "info" },
      { name = "JOBS_QUEUE_URL", value = "https://sqs.us-east-1.amazonaws.com/111122223333/notify-jobs" },
      { name = "SMS_SENDER_ID", value = "EXAMPLEORG" },
    ]
  }])
}

resource "aws_ecs_service" "notify" {
  name            = "notify-svc"
  cluster         = "prod"
  task_definition = aws_ecs_task_definition.notify.arn
  desired_count   = 3
  launch_type     = "FARGATE"

  load_balancer {
    target_group_arn = "arn:aws:elasticloadbalancing:us-east-1:111122223333:targetgroup/notify-svc/0123456789abcdef"
    container_name   = "app"
    container_port   = 8080
  }

  network_configuration {
    subnets         = ["subnet-0a1b2c3d4e5f60718", "subnet-0b2c3d4e5f6071829"]
    security_groups = ["sg-0c3d4e5f607182930"]
  }
}

variable "task_role_arn" {
  type = string
}

variable "image_tag" {
  type = string
}
