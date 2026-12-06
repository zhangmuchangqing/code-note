import { post } from '@/utils/request'
import { type DebugAppResponse } from '@/models/app.ts'

export const debugApp = (app_id: string, query: string) => {
  return post<DebugAppResponse>(`/api/${app_id}/debug`, {
    body: { query },
  })
}
