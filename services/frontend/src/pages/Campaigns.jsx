import React, { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useVirtualizer } from '@tanstack/react-virtual'
import { FiRefreshCw, FiFilter, FiChevronRight } from 'react-icons/fi'
import { api } from '../lib/api'
import { useStore } from '../store/useStore'
import LoadingSpinner from '../components/LoadingSpinner'
import toast from 'react-hot-toast'

export default function Campaigns() {
  const { accountId, setAccountId } = useStore()
  const [status, setStatus] = useState('ACTIVE')
  const [selectedCampaign, setSelectedCampaign] = useState(null)

  const parentRef = React.useRef()

  // Načtení kampaní
  const { data: campaignsData, isLoading, refetch } = useQuery({
    queryKey: ['campaigns', accountId, status],
    queryFn: () => api.getCampaigns({ account_id: accountId, status, limit: 100 }),
    enabled: !!accountId,
  })

  const campaigns = campaignsData?.data || []

  // Virtualizace pro velké množství dat
  const rowVirtualizer = useVirtualizer({
    count: campaigns.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 80,
    overscan: 5,
  })

  const handleRefresh = () => {
    toast.promise(
      refetch(),
      {
        loading: 'Načítám kampaně...',
        success: 'Kampaně načteny',
        error: 'Chyba při načítání kampaní',
      }
    )
  }

  if (!accountId) {
    return (
      <div className="space-y-6">
        <h1 className="text-3xl font-bold text-white">Kampaně</h1>
        <div className="bg-slate-800 rounded-lg p-12 border border-slate-700 text-center">
          <p className="text-slate-400 mb-4">
            Nejprve nastavte ID Meta reklamního účtu v Nastavení
          </p>
          <button
            onClick={() => window.location.href = '/settings'}
            className="px-6 py-3 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition-colors"
          >
            Přejít na Nastavení
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">Kampaně</h1>
          <p className="mt-2 text-slate-400">
            Správa a monitoring Meta reklamních kampaní
          </p>
        </div>
        <button
          onClick={handleRefresh}
          disabled={isLoading}
          className="flex items-center space-x-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition-colors disabled:opacity-50"
        >
          <FiRefreshCw className={isLoading ? 'animate-spin' : ''} />
          <span>Obnovit</span>
        </button>
      </div>

      {/* Filters */}
      <div className="bg-slate-800 rounded-lg p-4 border border-slate-700">
        <div className="flex items-center space-x-4">
          <FiFilter className="text-slate-400" />
          <select
            value={status}
            onChange={(e) => setStatus(e.target.value)}
            className="px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="ACTIVE">Aktivní</option>
            <option value="PAUSED">Pozastavené</option>
            <option value="ARCHIVED">Archivované</option>
          </select>
          <div className="text-sm text-slate-400">
            Zobrazeno: {campaigns.length} kampaní
          </div>
        </div>
      </div>

      {/* Campaigns List with Virtualization */}
      <div className="bg-slate-800 rounded-lg border border-slate-700 overflow-hidden">
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <LoadingSpinner />
          </div>
        ) : campaigns.length === 0 ? (
          <div className="flex items-center justify-center h-64 text-slate-400">
            Žádné kampaně nenalezeny
          </div>
        ) : (
          <div
            ref={parentRef}
            className="h-[600px] overflow-auto"
            style={{ contain: 'strict' }}
          >
            <div
              style={{
                height: `${rowVirtualizer.getTotalSize()}px`,
                width: '100%',
                position: 'relative',
              }}
            >
              {rowVirtualizer.getVirtualItems().map((virtualRow) => {
                const campaign = campaigns[virtualRow.index]
                return (
                  <div
                    key={virtualRow.key}
                    style={{
                      position: 'absolute',
                      top: 0,
                      left: 0,
                      width: '100%',
                      height: `${virtualRow.size}px`,
                      transform: `translateY(${virtualRow.start}px)`,
                    }}
                  >
                    <div
                      onClick={() => setSelectedCampaign(campaign)}
                      className="p-4 border-b border-slate-700 hover:bg-slate-700 cursor-pointer transition-colors"
                    >
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <div className="flex items-center space-x-3">
                            <h3 className="font-medium text-white">{campaign.name}</h3>
                            <span
                              className={`px-2 py-1 text-xs rounded-full ${
                                campaign.effective_status === 'ACTIVE'
                                  ? 'bg-green-500/20 text-green-400'
                                  : 'bg-yellow-500/20 text-yellow-400'
                              }`}
                            >
                              {campaign.effective_status}
                            </span>
                          </div>
                          <div className="mt-1 text-sm text-slate-400">
                            {campaign.objective} • Budget: {campaign.daily_budget || campaign.lifetime_budget} Kč
                          </div>
                        </div>
                        <FiChevronRight className="text-slate-400" />
                      </div>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>
        )}
      </div>

      {/* Selected Campaign Detail */}
      {selectedCampaign && (
        <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
          <div className="bg-slate-800 rounded-lg max-w-2xl w-full max-h-[80vh] overflow-auto">
            <div className="p-6 border-b border-slate-700 flex items-center justify-between">
              <h2 className="text-xl font-bold">Detail kampaně</h2>
              <button
                onClick={() => setSelectedCampaign(null)}
                className="text-slate-400 hover:text-white"
              >
                ✕
              </button>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <div className="text-sm text-slate-400">Název</div>
                <div className="text-white font-medium">{selectedCampaign.name}</div>
              </div>
              <div>
                <div className="text-sm text-slate-400">ID</div>
                <div className="text-white font-mono text-sm">{selectedCampaign.id}</div>
              </div>
              <div>
                <div className="text-sm text-slate-400">Cíl</div>
                <div className="text-white">{selectedCampaign.objective}</div>
              </div>
              <div>
                <div className="text-sm text-slate-400">Status</div>
                <div className="text-white">{selectedCampaign.effective_status}</div>
              </div>
              <div>
                <div className="text-sm text-slate-400">Budget</div>
                <div className="text-white">
                  {selectedCampaign.daily_budget
                    ? `${selectedCampaign.daily_budget} Kč / den`
                    : `${selectedCampaign.lifetime_budget} Kč celkem`
                  }
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
