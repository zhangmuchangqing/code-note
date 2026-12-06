import{type BaseResponse} from '@/models/base.ts'


//应用预览与调试接口响应
// 注意：后端实际返回 { code, data: {}, message: "AI回复内容" }
// 回复内容在 message 字段，不在 data.content 中
export type DebugAppResponse = BaseResponse<Record<string, unknown>>
