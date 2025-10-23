# Filter Workflow

## 工作流概述

Automated workflow: Filter Workflow. This workflow integrates 7 different services: webhook, filter, stickyNote, clearbit, stopAndError. It contains 15 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0414_Webhook_Filter_Create_Webhook.json`
- **工作流名称**: Filter Workflow
- **触发方式**: Webhook触发
- **节点数量**: 7 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Clearbit**
- **Slack**

## 工作流结构

- **功能节点**: 7 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 10 个连接

### 节点列表

#### 主要功能节点

1. **Filter out common personal emails** (`filter`)
   - Saves on Enrichment credits
2. **No clearbit enrichment available** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
3. **Enrich user with Clearbit** (`clearbit`)
   -  Clearbit returns a 404 error (and in n8n empty output payload) when email is not found
   - 资源: person
4. **Get company info** (`clearbit`)
   - This clearbit node performs automated tasks as part of the workflow.
5. **Filter for high value leads** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **On new Discourse user** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
7. **Post message in Channel** (`slack`)
   - This slack node performs automated tasks as part of the workflow.

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

## 元数据

- **创建时间**: 2025-09-29T07:08:00.193072
- **更新时间**: 2025-09-29T07:08:00.193091
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
