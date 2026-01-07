import React from 'react'
import { useQuery } from '@tanstack/react-query'
import { FiTrendingUp, FiDollarSign, FiTarget, FiActivity } from 'react-icons/fi'
import { api } from '../lib/api'
import StatCard from '../components/StatCard'
import LoadingSpinner from '../components/LoadingSpinner'

export default function Dashboard() {
  const { data: health } = useQuery({
    queryKey: ['health'],
    queryFn: api.getHealth,
    refetchInterval: 30000, // Každých 30 sekund
  })

  const stats = [
    {
      name: 'Aktivní kampaně',
      value: '0',
      icon: FiTarget,
      change: '+0%',
      changeType: 'positive',
    },
    {
      name: 'ROAS',
      value: '0.00',
      icon: FiTrendingUp,
      change: '+0%',
      changeType: 'positive',
    },
    {
      name: 'Spend (měsíc)',
      value: '0 Kč',
      icon: FiDollarSign,
      change: '-0%',
      changeType: 'positive',
    },
    {
      name: 'Conversion Rate',
      value: '0.00%',
      icon: FiActivity,
      change: '+0%',
      changeType: 'positive',
    },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white">Dashboard</h1>
        <p className="mt-2 text-slate-400">
          Přehled vašich Meta reklamních kampaní
        </p>
      </div>

      {/* System Status */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">Stav systému</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="flex items-center space-x-3">
            <div
              className={`w-3 h-3 rounded-full ${
                health?.services?.meta_ads?.status === 'healthy'
                  ? 'bg-green-500'
                  : 'bg-red-500'
              }`}
            />
            <span className="text-slate-300">Meta Ads Service</span>
          </div>
          <div className="flex items-center space-x-3">
            <div
              className={`w-3 h-3 rounded-full ${
                health?.services?.ai_service?.status === 'healthy'
                  ? 'bg-green-500'
                  : 'bg-red-500'
              }`}
            />
            <span className="text-slate-300">AI Service</span>
          </div>
          <div className="flex items-center space-x-3">
            <div
              className={`w-3 h-3 rounded-full ${
                health?.status === 'healthy' ? 'bg-green-500' : 'bg-yellow-500'
              }`}
            />
            <span className="text-slate-300">API Gateway</span>
          </div>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => (
          <StatCard key={stat.name} stat={stat} />
        ))}
      </div>

      {/* Quick Start */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">Rychlý start</h2>
        <div className="space-y-4">
          <div className="flex items-start space-x-4">
            <div className="flex-shrink-0 w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center text-sm font-bold">
              1
            </div>
            <div>
              <h3 className="font-medium text-white">Připojte Meta účet</h3>
              <p className="text-sm text-slate-400 mt-1">
                Nastavte přístupové údaje k Meta Ads API v sekci Nastavení
              </p>
            </div>
          </div>
          <div className="flex items-start space-x-4">
            <div className="flex-shrink-0 w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center text-sm font-bold">
              2
            </div>
            <div>
              <h3 className="font-medium text-white">Načtěte kampaně</h3>
              <p className="text-sm text-slate-400 mt-1">
                Přejděte do sekce Kampaně a načtěte své reklamní kampaně
              </p>
            </div>
          </div>
          <div className="flex items-start space-x-4">
            <div className="flex-shrink-0 w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center text-sm font-bold">
              3
            </div>
            <div>
              <h3 className="font-medium text-white">Spusťte AI analýzu</h3>
              <p className="text-sm text-slate-400 mt-1">
                V sekci Analýza nechte AI prozkoumat vaše kampaně a navrhnout optimalizace
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
