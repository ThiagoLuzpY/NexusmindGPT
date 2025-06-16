import { useState } from 'react'
import { Card, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { Sparkles, LineChart, BotMessageSquare } from 'lucide-react'

export default function NexusMindDashboard() {
  const [question, setQuestion] = useState('')
  const [chat, setChat] = useState([
    {
      sender: 'ia',
      text: '📊 Relatório do cliente analisado. Deseja explorar mais sobre vendas por cidade, ticket médio por canal ou prever o desempenho do próximo mês?',
      options: ['Ranking por cidade', 'Ticket médio por canal', 'Projeção de Julho']
    }
  ])

  const handleUserQuestion = () => {
    if (!question) return
    setChat([...chat, { sender: 'user', text: question }, {
      sender: 'ia',
      text: `Analisando sua pergunta: "${question}"...

🔍 A IA recomenda verificar as correlações com canais de venda nos últimos 90 dias. Deseja fazer isso?`,
      options: ['Sim, correlacionar canais', 'Mostrar em gráfico', 'Exportar JSON']
    }])
    setQuestion('')
  }

  return (
    <div className="min-h-screen bg-black text-white p-8 space-y-6">
      <h1 className="text-3xl font-bold text-center tracking-tight text-cyan-400">NexusMind™ v1.0</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="col-span-2 bg-gradient-to-br from-zinc-900 to-zinc-800 border border-cyan-500">
          <CardContent className="space-y-4">
            {chat.map((entry, index) => (
              <div key={index} className={`p-4 rounded-xl ${entry.sender === 'ia' ? 'bg-zinc-900 border-l-4 border-cyan-500' : 'bg-zinc-800 text-right'}`}>
                <p className="text-sm">{entry.text}</p>
                {entry.options && (
                  <div className="flex flex-wrap mt-2 gap-2">
                    {entry.options.map((opt, i) => (
                      <Button key={i} size="sm" variant="secondary" className="text-xs" onClick={() => setQuestion(opt)}>
                        {opt}
                      </Button>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-b from-zinc-800 to-zinc-900 border border-teal-500">
          <CardContent className="space-y-3">
            <div className="text-sm text-gray-300">Digite uma pergunta ou selecione uma opção:</div>
            <Input
              value={question}
              onChange={e => setQuestion(e.target.value)}
              placeholder="Ex: O que causou a queda no ticket médio de junho?"
              className="bg-zinc-800 border border-cyan-600"
            />
            <Button onClick={handleUserQuestion} className="w-full bg-cyan-600 hover:bg-cyan-500">
              <Sparkles className="w-4 h-4 mr-2" /> Perguntar à IA
            </Button>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}