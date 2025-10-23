# Lemlist Workflow

## 工作流概述

Automated workflow: Lemlist Workflow. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `0295_Webhook_Dropcontact_Create_Webhook.json`
- **工作流名称**: Lemlist Workflow
- **触发方式**: Webhook触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Dropcontact**
- **Hubspot**
- **Lemlist**
- **Slack**

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 11 个连接

### 节点列表

#### 主要功能节点

1. **Lemlist - Add lead to campaign** (`lemlist`)
   - This lemlist node performs automated tasks as part of the workflow.
   - 资源: lead
2. **HubSpot - Follow up task** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 资源: engagement
3. **Attempted to contact?** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Lonescale - New  Job Intent** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
5. **Dropcontact** (`dropcontact`)
   - This dropcontact node performs automated tasks as part of the workflow.
6. **HubSpot - Search company** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 操作: searchByDomain
   - 资源: company
7. **New Company?** (`if`)
   - This if node performs automated tasks as part of the workflow.
8. **Is Customer?** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Slack - Notify CS team on Slack1** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
10. **HubSpot Update Account** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: company
11. **HubSpot** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 操作: search
   - 资源: contact
12. **HubSpot Create Account** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 资源: company
13. **Is Account in Hubspot** (`if`)
   - This if node performs automated tasks as part of the workflow.
14. **HubSpot - Create/Update Contact** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 资源: contact
15. **Slack - Notify sales team on Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
16. **Open Deal?** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **email found** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **HubSpot - Linkedin Outreach** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 资源: engagement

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

- **创建时间**: 2025-09-29T07:08:00.158739
- **更新时间**: 2025-09-29T07:08:00.158752
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
