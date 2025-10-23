# Shopify + Mautic

## 工作流概述

Automated workflow: Shopify + Mautic. This workflow integrates 10 different services: webhook, stickyNote, mautic, graphql, set. It contains 28 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1526_Mautic_Webhook_Automation_Webhook.json`
- **工作流名称**: Shopify + Mautic
- **触发方式**: 自动触发, Webhook触发
- **节点数量**: 20 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Graphql**
- **Mautic**
- **Shopify Trigger**

## 工作流结构

- **功能节点**: 20 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **Shopify Trigger** (`shopifyTrigger`)
   - This shopifyTrigger node performs automated tasks as part of the workflow.
2. **Accepts Marketing?** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Accepts Marketing?1** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
5. **Add to confirmed segment** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 资源: contactSegment
6. **Remove from confirmed segment** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 操作: remove
   - 资源: contactSegment
7. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
8. **Crypto** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
9. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **No Operation, do nothing1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
11. **GraphQL** (`graphql`)
   - This graphql node performs automated tasks as part of the workflow.
12. **Marketing Consent - subscribed** (`graphql`)
   - This graphql node performs automated tasks as part of the workflow.
13. **Marketing Consent - unsubscribed** (`graphql`)
   - This graphql node performs automated tasks as part of the workflow.
14. **Mautic - Accepts Marketing?** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **Customer exists?** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **No Operation, do nothing2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
17. **Set Shopify Subdomain** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Search for Contact by Email** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 操作: getAll
19. **Contact exists?** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Create a new contact** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:50.946733
- **更新时间**: 2025-09-29T07:07:50.946740
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
