# Klicktipp Workflow

## 工作流概述

Automated workflow: Klicktipp Workflow. This workflow integrates 7 different services: stickyNote, calendlyTrigger, splitOut, set, if. It contains 19 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0660_Calendly_Noop_Create_Triggered.json`
- **工作流名称**: Klicktipp Workflow
- **触发方式**: 自动触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Calendly Trigger**
- **N8N Nodes Klicktipp.Klicktipp**

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Subscribe invitee booking in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Adds the invitee to the KlickTipp subscriber list, associating them with the relevant booking details. In this step an array of the guests email addresses is saved in the record to navigate guest cancellations. In case of cancellations Calendly does not provide an array of guests and therefore this information needs to be read from the invitee record.
   - 操作: subscribe
   - 资源: subscriber
2. **Subscribe guest booking in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Adds guests to the KlickTipp subscriber list for the associated booking.
   - 操作: subscribe
   - 资源: subscriber
3. **Subscribe guest cancellation in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Handles cancellations by removing guests from the subscriber list in KlickTipp.
   - 操作: subscribe
   - 资源: subscriber
4. **Subscribe invitee cancellation in KlickTipp** (`n8n-nodes-klicktipp.klicktipp`)
   - Handles cancellations by removing the invitee from the subscriber list in KlickTipp.
   - 操作: subscribe
   - 资源: subscriber
5. **Split Out guest bookings** (`splitOut`)
   - Splits the guests into individual items for processing their bookings.
6. **Split Out guest cancellations** (`splitOut`)
   - Splits the guests into individual items for processing their cancellations.
7. **Guests booking check** (`if`)
   - Validates if there are any guests associated with the booking to process them separately.
8. **Subscribe invitee to empty guest addresses field** (`n8n-nodes-klicktipp.klicktipp`)
   - Writes "null" into the field which saves the array of the guests email addresses to prevent errors when rebooking.
   - 操作: subscribe
   - 资源: subscriber
9. **New Calendly event** (`calendlyTrigger`)
   - This node triggers the workflow whenever an event is booked or canceled in Calendly.
10. **Convert data for KlickTipp** (`set`)
   - Formats the timestamps provided by Calendly so they are within the format that KlickTipp expects. UNIX Timestamps for date and date&time values and the time fields expects to receive the time in amounts of seconds since midnight.
11. **Check event - booking or cancellation?** (`if`)
   - Validates if an event booking or cancellation is being processed.
12. **List guests for booking** (`set`)
   - Prepares the guest data for subscription into KlickTipp during booking.
13. **List guests for cancellation** (`set`)
   - Prepares the guest data for subscription removal in KlickTipp during cancellations.
14. **Guests cancellation check** (`if`)
   - Validates if there are guest email addresses within the result of the subscription process of the invitee cancellation so that the cancellations can be transmitted as well. Since Calendly does not provide a list of guests upon cancellation we store this information inside the invitee contact in KlickTipp and read it out.
15. **Rescheduling check** (`if`)
   - This node checks whether the cancellation is due to a rescheduling of the original booking or not. In case it is a rescheduling, we are not overwriting the string of guest email addresses within the invitee record.
16. **Invitee did not add guests to the booking** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
17. **Event was rescheduled** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
18. **No guest email addresses found** (`noOp`)
   - If no guest E-Mail Addresses were found inside the invitee record there are no guest cancellations that must be processed as there were no guests involved in the original event booking.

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

- **创建时间**: 2025-09-29T07:07:42.284198
- **更新时间**: 2025-09-29T07:07:42.284210
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
