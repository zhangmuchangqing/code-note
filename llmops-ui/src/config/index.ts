//api请求接口前缀
export const apiPrefix: string = 'http://localhost:5000'
//业务状态码
export const httpCode = {
  success: 'success',
  fail: 'fail',
  notFound: 'notFound',
  unauthorized: 'unauthorized',
  forbidden: 'forbidden',
  validate: 'validate',
} as const
