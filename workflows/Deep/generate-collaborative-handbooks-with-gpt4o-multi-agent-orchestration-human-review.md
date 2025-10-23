# Pyragogy AI Village - Orchestrazione Master (Architettura Profonda V2)

## 工作流概述

Production-ready workflow: Pyragogy AI Village - Orchestrazione Master (Architettura Profonda V2). This workflow has been optimized for production use with comprehensive error handling, security, and documentation.

## 基本信息

- **文件名**: `generate-collaborative-handbooks-with-gpt4o-multi-agent-orchestration-human-review.json`
- **工作流名称**: Pyragogy AI Village - Orchestrazione Master (Architettura Profonda V2)
- **触发方式**: Webhook触发, Webhook触发
- **节点数量**: 35 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **Github**
- **Open Ai**
- **Postgres**

## 工作流结构

- **功能节点**: 35 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Start** (`start`)
2. **Webhook Trigger** (`webhook`)
3. **Check DB Connection** (`postgres`)
   - 操作: executeQuery
4. **Meta-Orchestrator** (`openAi`)
   - 资源: chat
5. **Parse Orchestration Plan** (`function`)
6. **More Agents to Run?** (`if`)
7. **Prepare Agent Input** (`function`)
8. **Route Agents with Switch** (`switch`)
9. **Summarizer Agent** (`openAi`)
   - 资源: chat
10. **Synthesizer Agent** (`openAi`)
   - 资源: chat
11. **Peer Reviewer Agent** (`openAi`)
   - 资源: chat
12. **Sensemaking Agent** (`openAi`)
   - 资源: chat
13. **Prompt Engineer Agent** (`openAi`)
   - 资源: chat
14. **Onboarding/Explainer Agent** (`openAi`)
   - 资源: chat
15. **Add Handbook Metadata** (`function`)
16. **Generate Content for Review** (`function`)
17. **Generate Review ID** (`function`)
18. **Send Review Request Email** (`emailSend`)
19. **Wait for Human Approval** (`wait`)
20. **Human Decision Split** (`if`)
21. **Save to handbook_entries** (`postgres`)
   - 操作: insert
22. **Prepare Approved Contribution Data** (`function`)
23. **Save Agent Contribution (Approved)** (`postgres`)
   - 操作: insert
24. **Generate GitHub File Path** (`function`)
25. **GitHub Enabled?** (`if`)
26. **Commit to GitHub (Approved)** (`github`)
   - 操作: createUpdate
   - 资源: file
27. **Log Human Rejection** (`function`)
28. **Merge Archivist Paths** (`merge`)
29. **Evaluate Board Consensus** (`function`)
30. **Check Redraft Needed** (`if`)
31. **Handle Redraft** (`function`)
32. **Process Agent Output** (`function`)
33. **Slack Enabled?** (`if`)
34. **Notify Slack** (`slack`)
35. **Final Response** (`respondToWebhook`)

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

- **创建时间**: 2025-09-29T07:07:44.263435
- **更新时间**: 2025-09-29T07:07:44.263448
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
