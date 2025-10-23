# LinkedIn Profile Finder via Form using Bright Data & GPT-4o-mini

## 工作流概述

Automated workflow: LinkedIn Profile Finder via Form using Bright Data & GPT-4o-mini. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `1937_Splitout_Limit_Automation_Triggered.json`
- **工作流名称**: LinkedIn Profile Finder via Form using Bright Data & GPT-4o-mini
- **触发方式**: 自动触发
- **节点数量**: 19 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **N8N Nodes Brightdata.Bright Data**
- **No Op**

## 工作流结构

- **功能节点**: 19 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 11 个连接

### 节点列表

#### 主要功能节点

1. **Extract Body and Title from Website** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
2. **When User Completes Form** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
3. **Get LinkedIn Entry on Google** (`n8n-nodes-brightdata.brightData`)
   - This brightData node performs automated tasks as part of the workflow.
4. **Parse Google Results** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
5. **Form Not Found** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
6. **Get only Matching Profiles** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
7. **Limit to 1 Profile** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
8. **Extract Parsed Results** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **LinkedIn Profile is Found?** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Edit Url LinkedIn** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Edit Company Search** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Extract Body and Title from Website1** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
13. **Get Company on Google** (`n8n-nodes-brightdata.brightData`)
   - This brightData node performs automated tasks as part of the workflow.
14. **Parse Google Results for Company** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
15. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
16. **Create a Followup for Company and Person** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
17. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
18. **Send Email** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
19. **Form Email Sent** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion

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

- **创建时间**: 2025-09-29T07:07:54.676047
- **更新时间**: 2025-09-29T07:07:54.676059
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
