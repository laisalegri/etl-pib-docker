terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# AWS simulada (Moto). Na AWS real, apague tudo de access_key até endpoints.
provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true

  endpoints {
    s3 = "http://moto:5000"
  }
}

variable "nome_bucket" {
  default = "secretaria-sc-dados"
}

resource "aws_s3_bucket" "dados" {
  bucket        = var.nome_bucket
  force_destroy = true
}

output "bucket" {
  value = aws_s3_bucket.dados.bucket
}
