import { defineStore } from 'pinia'
import { ref } from 'vue'
// 定义一个初始值
interface Account {
  name: 'zz'
  email: 'zz@example.com'
  avatar: ''
}

const initAccount: Account = {
  name: 'zz',
  email: 'zz@example.com',
  avatar: '',
}
export const useAccountStore = defineStore('account', () => {
  // 定义数据
  const account = ref({...initAccount})
  // 函数、动作
  function update(params: any) {
    Object.assign(account.value, params)
  }
  function clear() {
    account.value = {...initAccount}
  }
  return { account, update, clear }
})
