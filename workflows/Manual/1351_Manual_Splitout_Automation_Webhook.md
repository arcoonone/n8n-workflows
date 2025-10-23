# Scrape Today's Github Trend 13 Top Repositories

## 工作流概述

Automated workflow: Scrape Today's Github Trend 13 Top Repositories. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `1351_Manual_Splitout_Automation_Webhook.json`
- **工作流名称**: Scrape Today's Github Trend 13 Top Repositories
- **触发方式**: 手动触发
- **节点数量**: 7 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 7 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Extract Box** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
3. **Request to Github Trend** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Turn to a list** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
5. **Set Result Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Extract repository data** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
7. **Extract all repositories** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent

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

- **创建时间**: 2025-09-29T07:07:49.846183
- **更新时间**: 2025-09-29T07:07:49.846196
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
