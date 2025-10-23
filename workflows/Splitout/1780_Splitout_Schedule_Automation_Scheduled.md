# Shopify order UTM to Baserow

## 工作流概述

Automated workflow: Shopify order UTM to Baserow. This workflow integrates 8 different services: stickyNote, scheduleTrigger, graphql, splitOut, set. It contains 12 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1780_Splitout_Schedule_Automation_Scheduled.json`
- **工作流名称**: Shopify order UTM to Baserow
- **触发方式**: 定时触发
- **节点数量**: 8 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Baserow**
- **Graphql**

## 工作流结构

- **功能节点**: 8 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Baserow** (`baserow`)
   - This baserow node performs automated tasks as part of the workflow.
   - 操作: create
2. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
3. **Set Shopify Subdomain** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Get orders from Shopify** (`graphql`)
   - This graphql node performs automated tasks as part of the workflow.
5. **Every day at 00:00** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
6. **Split Shopify data into n8n items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
7. **Transform incoming data structure** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Check if "Campaign" is present** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:54.444260
- **更新时间**: 2025-09-29T07:07:54.444272
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
