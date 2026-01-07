import React, { useState } from 'react'
import { FiSave, FiCheck } from 'react-icons/fi'
import { useStore } from '../store/useStore'
import toast from 'react-hot-toast'

export default function Settings() {
  const { accountId, setAccountId, aiProvider, setAiProvider } = useStore()
  const [formData, setFormData] = useState({
    accountId: accountId || '',
  })

  const handleSave = () => {
    if (formData.accountId) {
      setAccountId(formData.accountId)
      toast.success('Nastavení uloženo')
    } else {
      toast.error('Vyplňte Meta Ad Account ID')
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white">Nastavení</h1>
        <p className="mt-2 text-slate-400">
          Konfigurace RejpAI optimalizátoru
        </p>
      </div>

      {/* Meta Ads Configuration */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">Meta Ads API</h2>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Ad Account ID
            </label>
            <input
              type="text"
              value={formData.accountId}
              onChange={(e) =>
                setFormData({ ...formData, accountId: e.target.value })
              }
              placeholder="act_123456789"
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <p className="mt-1 text-xs text-slate-400">
              Formát: act_XXXXXXXXX (najdete v Meta Ads Manageru)
            </p>
          </div>
        </div>
      </div>

      {/* AI Configuration */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">AI Konfigurace</h2>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Výchozí AI Provider
            </label>
            <select
              value={aiProvider}
              onChange={(e) => setAiProvider(e.target.value)}
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="openai">OpenAI (GPT-4)</option>
              <option value="gemini">Google Gemini</option>
              <option value="claude">Anthropic Claude</option>
            </select>
          </div>

          <div className="p-4 bg-blue-500/10 border border-blue-500/20 rounded-lg">
            <p className="text-sm text-blue-300">
              <strong>Poznámka:</strong> API klíče jsou nastaveny v .env souboru na serveru.
              Pro změnu klíčů upravte .env a restartujte služby.
            </p>
          </div>
        </div>
      </div>

      {/* Optimization Goals */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">Optimalizační cíle</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Cílový ROAS
            </label>
            <input
              type="number"
              defaultValue="4.0"
              step="0.1"
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Max CPC (Kč)
            </label>
            <input
              type="number"
              defaultValue="50"
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Min. Conversion Rate (%)
            </label>
            <input
              type="number"
              defaultValue="2.0"
              step="0.1"
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">
              Max CPM (Kč)
            </label>
            <input
              type="number"
              defaultValue="100"
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>
      </div>

      {/* Setup Instructions */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">Návod k nastavení Meta přístupů</h2>
        <div className="space-y-4 text-slate-300">
          <div>
            <h3 className="font-medium text-white mb-2">1. Vytvoření Meta App</h3>
            <ul className="list-disc list-inside space-y-1 text-sm ml-4">
              <li>Přejděte na <a href="https://developers.facebook.com/apps" target="_blank" rel="noopener noreferrer" className="text-blue-400 hover:underline">developers.facebook.com/apps</a></li>
              <li>Klikněte na "Create App" a vyberte typ "Business"</li>
              <li>Vyplňte název aplikace a kontaktní email</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-white mb-2">2. Aktivace Marketing API</h3>
            <ul className="list-disc list-inside space-y-1 text-sm ml-4">
              <li>V nastavení aplikace přidejte produkt "Marketing API"</li>
              <li>Projděte proces schválení a ověření</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-white mb-2">3. Získání přístupových údajů</h3>
            <ul className="list-disc list-inside space-y-1 text-sm ml-4">
              <li>App ID a App Secret najdete v základním nastavení aplikace</li>
              <li>Access Token vygenerujete v sekci "Tools" → "Access Token Tool"</li>
              <li>Token musí mít oprávnění: ads_read, ads_management</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-white mb-2">4. Nastavení v RejpAI</h3>
            <ul className="list-disc list-inside space-y-1 text-sm ml-4">
              <li>Zkopírujte .env.example jako .env</li>
              <li>Vyplňte META_APP_ID, META_APP_SECRET a META_ACCESS_TOKEN</li>
              <li>Restartujte služby: docker-compose restart</li>
            </ul>
          </div>
        </div>
      </div>

      {/* Save Button */}
      <div className="flex justify-end">
        <button
          onClick={handleSave}
          className="flex items-center space-x-2 px-6 py-3 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition-colors"
        >
          <FiSave />
          <span>Uložit nastavení</span>
        </button>
      </div>
    </div>
  )
}
