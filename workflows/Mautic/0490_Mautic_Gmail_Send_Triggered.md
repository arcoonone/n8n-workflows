# Unsubscribe Mautic contacts from automated unsubscribe emails

## 工作流概述

Automated workflow: Unsubscribe Mautic contacts from automated unsubscribe emails. This workflow integrates 7 different services: stickyNote, mautic, code, gmailTrigger, set. It contains 16 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0490_Mautic_Gmail_Send_Triggered.json`
- **工作流名称**: Unsubscribe Mautic contacts from automated unsubscribe emails
- **触发方式**: 自动触发
- **节点数量**: 11 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Gmail Trigger**
- **Mautic**

## 工作流结构

- **功能节点**: 11 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
2. **Is automated unsubscribe?** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Add to unsubscribed segment** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 资源: contactSegment
4. **Remove newsletter segment** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 操作: remove
   - 资源: contactSegment
5. **Reply Unsubscribe Message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: reply
6. **Add to Do Not Contact List** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 操作: editDoNotContactList
7. **Extract Email from 'From' Field** (`code`)
   - This code node performs automated tasks as part of the workflow.
8. **Extract Unique Email Addresses** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Get Mautic Contact ID from Email Address** (`mautic`)
   - This mautic node performs automated tasks as part of the workflow.
   - 操作: getAll
10. **If Contact Exists in Mautic** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:50.917339
- **更新时间**: 2025-09-29T07:07:50.917358
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
