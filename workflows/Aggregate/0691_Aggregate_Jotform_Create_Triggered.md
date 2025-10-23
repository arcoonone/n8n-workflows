# Klicktipp Workflow

## 工作流概述

Automated workflow: Klicktipp Workflow. This workflow integrates 8 different services: stickyNote, splitOut, merge, set, aggregate. It contains 14 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0691_Aggregate_Jotform_Create_Triggered.json`
- **工作流名称**: Klicktipp Workflow
- **触发方式**: 自动触发
- **节点数量**: 13 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Jot Form Trigger**
- **N8N Nodes Klicktipp.Klicktipp**

## 工作流结构

- **功能节点**: 13 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Subscribe contact in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Adds the contact to KlickTipp using the transformed webinar registration data.
   - 操作: subscribe
   - 资源: subscriber
2. **Convert and set webinar data** (`set`)
   - This node formats the data received from the Jotform submission, ensuring it is correctly formatted for further processing at the KlickTipp API endpoint.
3. **New webinar booking via JotForm** (`jotFormTrigger`)
   - Triggers the workflow when a new form submission is received on JotForm.
4. **Define Array of tags from Jotform** (`set`)
   - This node defines tags based on the form submission, such as the webinar selection, date, and reminder interval, and saves them as an array for further processing.
5. **Split Out Jotform tags** (`splitOut`)
   - In this node we split the created array again into items so we can merge them with the existing tags we request from KlickTipp.
6. **Tag contact directly in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Applies existing tags to a subscriber in KlickTipp. This enables the use of specific signatures, sign out automations as well as the automation of emails and campaigns or other automations.
   - 资源: contact-tagging
7. **Tag creation check** (`if`)
   - This node checks the result of the tag comparison and branches the workflow accordingly in order to directly tag the contact or to create the tag first and to then follow through with the tagging.
8. **Aggregate tags to add to contact** (`aggregate`)
   - This node aggregates all IDs of the existing tags to a list.
9. **Create the tag in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Creates a new tag in KlickTipp if it does not already exist.
   - 操作: create
10. **Aggregate array of created tags** (`aggregate`)
   - This node aggregates all IDs of the newly created tags to a list.
11. **Tag contact KlickTipp after trag creation** (`n8n-nodes-klicktipp.klicktipp`)
   - Associates a specific tag with a subscriber in KlickTipp using their email address. This enables the use of specific signatures, signout automations as well as the automation of emails and campaigns or other automations.
   - 资源: contact-tagging
12. **Get list of all existing tags** (`n8n-nodes-klicktipp.klicktipp`)
   - This node fetches all tags that already exist in KlickTipp.
13. **Merge** (`merge`)
   - This node merges the tags which are fetched via the form with the existing tags we requested in order to identify if new tags need to be created.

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

- **创建时间**: 2025-09-29T07:07:41.898028
- **更新时间**: 2025-09-29T07:07:41.898040
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
