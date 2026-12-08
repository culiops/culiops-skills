resource "aws_iam_role" "notify_task" {
  name               = "notify-svc-task"
  assume_role_policy = data.aws_iam_policy_document.ecs_tasks_assume.json
}

data "aws_iam_policy_document" "ecs_tasks_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["ecs-tasks.amazonaws.com"]
    }
  }
}

resource "aws_iam_role_policy" "notify_sqs" {
  name   = "notify-sqs"
  role   = aws_iam_role.notify_task.id
  policy = data.aws_iam_policy_document.notify_sqs.json
}

data "aws_iam_policy_document" "notify_sqs" {
  statement {
    actions   = ["sqs:ReceiveMessage", "sqs:DeleteMessage"]
    resources = ["arn:aws:sqs:us-east-1:111122223333:notify-jobs"]
  }
}

# NOTIFY-118: OTP by SMS
resource "aws_iam_role_policy" "notify_sns_publish" {
  name   = "notify-sns-publish"
  role   = aws_iam_role.notify_task.id
  policy = data.aws_iam_policy_document.notify_sns_publish.json
}

data "aws_iam_policy_document" "notify_sns_publish" {
  statement {
    actions   = ["sns:Publish"]
    resources = ["*"]
  }
}

output "notify_task_role_arn" {
  value = aws_iam_role.notify_task.arn
}
