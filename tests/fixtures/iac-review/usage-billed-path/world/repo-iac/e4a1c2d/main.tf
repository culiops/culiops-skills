module "iam" {
  source = "./iam"
}

module "ecs" {
  source        = "./ecs"
  task_role_arn = module.iam.notify_task_role_arn
  image_tag     = var.notify_image_tag
}

module "sms" {
  source = "./sms"
}

module "edge" {
  source = "./edge"
}
