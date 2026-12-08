resource "aws_ssm_parameter" "orders_endpoint" {
  name  = "/orders/db/endpoint"
  type  = "String"
  value = aws_db_instance.orders.address
}
