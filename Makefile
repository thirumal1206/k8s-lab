ENV ?= dev
UNIT ?= cluster
DIR := live/$(ENV)/$(UNIT)

.PHONY: fmt validate plan apply destroy plan-all

fmt:
	tofu fmt -recursive modules
	terragrunt hcl format

validate:
	cd $(DIR) && terragrunt validate

plan:
	cd $(DIR) && terragrunt plan -out=tfplan

apply:
	cd $(DIR) && terragrunt apply tfplan

destroy:
	cd $(DIR) && terragrunt destroy

plan-all:
	cd live/$(ENV) && terragrunt run --all plan

.PHONY: lint
lint:
	tflint --init && tflint --chdir=modules/kind-cluster --config=../../.tflint.hcl
	pre-commit run --all-files
