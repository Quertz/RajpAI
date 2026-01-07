import { create } from 'zustand'
import { persist } from 'zustand/middleware'

export const useStore = create(
  persist(
    (set) => ({
      // Meta Ads
      accountId: '',
      setAccountId: (accountId) => set({ accountId }),

      // AI Provider
      aiProvider: 'openai',
      setAiProvider: (provider) => set({ aiProvider: provider }),

      // UI State
      sidebarOpen: true,
      setSidebarOpen: (open) => set({ sidebarOpen: open }),
    }),
    {
      name: 'rejpai-storage',
    }
  )
)
