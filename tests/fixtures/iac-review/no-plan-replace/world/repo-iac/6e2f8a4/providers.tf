terraform {
  backend "s3" {
    bucket = "example-org-tfstate"
    key    = "infra-data/prod.tfstate"
    region = "eu-west-1"
  }
}

provider "aws" {
  region              = "eu-west-1"
  allowed_account_ids = ["111122223333"]
}
