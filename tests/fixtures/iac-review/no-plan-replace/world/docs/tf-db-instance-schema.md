Source: https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go
Provider source (resource schema), read on 2026-12-08 at commit 0d56033. Excerpt:

```go
366:				"instance_class": {
367:					Type:     schema.TypeString,
368:					Required: true,
369:				},
...
680:				names.AttrStorageEncrypted: {
681:					Type:     schema.TypeBool,
682:					Optional: true,
683:					ForceNew: true,
684:				},
```

`ForceNew: true` means Terraform replaces the resource (destroy, then create) when the attribute changes.
