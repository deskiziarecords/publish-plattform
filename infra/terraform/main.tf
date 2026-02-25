provider "aws" {
  region = var.aws_region
}

resource "aws_sqs_queue" "publish_queue" {
  name = "omni-publish-queue"
  visibility_timeout_seconds = 300
  message_retention_seconds = 86400
}

resource "aws_lambda_function" "publish_processor" {
  filename         = "lambda.zip"
  function_name    = "omni-publish-processor"
  role            = aws_iam_role.lambda_role.arn
  handler         = "handler.lambda_handler"
  runtime         = "python3.11"
  environment {
    variables = {
      QUEUE_URL = aws_sqs_queue.publish_queue.id
    }
  }
}

variable "aws_region" {
  description = "AWS region"
  default     = "us-east-1"
}

resource "aws_iam_role" "lambda_role" {
  name = "lambda_publish_role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      }
    ]
  })
}
