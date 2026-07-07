import { defineStore } from 'pinia'

export const useFilterStore = defineStore('filterStore', {
  state: () => ({
    filters: {}
  }),

  actions: {
    applyFilters(data) {
      return data || []
    }
  }
})
