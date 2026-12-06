import { apiPrefix, httpCode } from '@/config'
import {Message} from '@arco-design/web-vue'
//超时时间为100秒
const TIME_OUT = 100000

//基础配置
const baseFetchOption: RequestInit = {
  method: 'GET',
  mode: 'cors',
  credentials: 'include',
  headers: new Headers({
    'content-Type': 'application/json',
  }),
  redirect: 'follow',
}

//fetch参数类型
type FetchOptionType = Omit<RequestInit, 'body'> & {
  params?: Record<string, unknown>
  body?: BodyInit | Record<string, unknown> | null
}
//封装基础的fetch请求

const baseFetch = <T>(url: string, fetchOptions: FetchOptionType): Promise<T> => {
  //将所有的配置信息合并起来
  const options: typeof baseFetchOption & FetchOptionType = Object.assign(
    {},
    baseFetchOption,
    fetchOptions,
  )
  //组装url
  let urlWithPrefix = `${apiPrefix}${url.startsWith('/') ? url : `/${url}`}`
  //解构出对应的请求方法，params，body参数
  const { method, params, body } = options

  //   如果请求是GET方法，并且传递了params参数
  if (method === 'GET' && params) {
    const paramsArray: string[] = []
    //key1=value1,key2 = value2
    Object.keys(params).forEach((key: string) => {
      paramsArray.push(`${key}=${encodeURIComponent(params[key] as string)}`)
    })
    if (!urlWithPrefix.includes('?')) {
      urlWithPrefix += `?${paramsArray.join('&')}`
    } else {
      urlWithPrefix += `&${paramsArray.join('&')}`
    }
    delete options.params
  }
  //处理POST传递的数据
  if (body) {
    options.body = JSON.stringify(body)
  }
  //同时发起两个Promise（或者是说两个操作，看谁先返回，就先结束）
  return Promise.race([
    //使用定时器来检测是否超时
    new Promise<never>((_, reject) => {
      setTimeout(() => {
        reject(new Error('接口已超时'))
      }, TIME_OUT)
    }),
    //发起一个正常请求
    new Promise((resolve, reject) => {
      globalThis
        .fetch(urlWithPrefix, options as RequestInit)
        .then(async (res) => {
          const json = await res.json()
          if (json.code === httpCode.success) {
            resolve(json)
          } else {
            Message.error(json.message)
            reject(new Error(json.message))
          }
        })
        .catch((err) => {
          Message.error(err.message)
          reject(err)
        })
    }),
  ]) as Promise<T>
}

export const request = <T>(url: string, options = {}) => {
  return baseFetch<T>(url, options)
}
export const get = <T>(url: string, options = {}) => {
  return request<T>(url, Object.assign({}, options, { method: 'GET' }))
}

export const post = <T>(url: string, options = {}) => {
  return request<T>(url, Object.assign({}, options, { method: 'POST' }))
}
