<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import AppHeader from '../components/AppHeader.vue'
import { useSettingsStore } from '../stores/settings'
import type { Settings } from '../types'

const router = useRouter()
const { t } = useI18n()
const store = useSettingsStore()
const saving = ref(false)
const testing = ref(false)
const testResult = ref<'success' | 'error' | null>(null)

type LegacySettings = Partial<Settings> & {
  llm?: { api_key?: string }
}

function defaultSettings(): Settings {
  return {
    doubao: { access_token: '', app_id: '', api_key: '' },
    livekit: { url: '', api_key: '', api_secret: '' },
    model_providers: {
      dashscope_api_key: '',
      openai_api_key: '',
      atlascloud_api_key: '',
      cheaperinference_api_key: '',
      uberllm_api_key: '',
      runcrate_api_key: '',
      morse_api_key: '',
      atlara_api_key: '',
      requesty_api_key: '',
      opper_api_key: '',
      bf16_api_key: '',
      worldrouter_api_key: '',
      hopscotch_api_key: '',
      aigrow_api_key: '',
      trustedrouter_api_key: '',
      anubis_router_api_key: '',
      haryai_api_key: '',
      voight_api_key: '',
      nodecode_api_key: '',
      aiapi_network_api_key: '',
      quicksilverpro_api_key: '',
    },
    inference: { grpc_addr: 'localhost:50051' },
  }
}

function normalizeSettings(data?: LegacySettings): Settings {
  const defaults = defaultSettings()
  return {
    doubao: { ...defaults.doubao, ...data?.doubao },
    livekit: { ...defaults.livekit, ...data?.livekit },
    model_providers: {
      dashscope_api_key: data?.model_providers?.dashscope_api_key || '',
      openai_api_key: data?.model_providers?.openai_api_key || data?.llm?.api_key || '',
      atlascloud_api_key: data?.model_providers?.atlascloud_api_key || '',
      cheaperinference_api_key: data?.model_providers?.cheaperinference_api_key || '',
      uberllm_api_key: data?.model_providers?.uberllm_api_key || '',
      runcrate_api_key: data?.model_providers?.runcrate_api_key || '',
      morse_api_key: data?.model_providers?.morse_api_key || '',
      atlara_api_key: data?.model_providers?.atlara_api_key || '',
      requesty_api_key: data?.model_providers?.requesty_api_key || '',
      opper_api_key: data?.model_providers?.opper_api_key || '',
      bf16_api_key: data?.model_providers?.bf16_api_key || '',
      worldrouter_api_key: data?.model_providers?.worldrouter_api_key || '',
      hopscotch_api_key: data?.model_providers?.hopscotch_api_key || '',
      aigrow_api_key: data?.model_providers?.aigrow_api_key || '',
      trustedrouter_api_key: data?.model_providers?.trustedrouter_api_key || '',
      anubis_router_api_key: data?.model_providers?.anubis_router_api_key || '',
      haryai_api_key: data?.model_providers?.haryai_api_key || '',
      voight_api_key: data?.model_providers?.voight_api_key || '',
      nodecode_api_key: data?.model_providers?.nodecode_api_key || '',
      aiapi_network_api_key: data?.model_providers?.aiapi_network_api_key || '',
      quicksilverpro_api_key: data?.model_providers?.quicksilverpro_api_key || '',
    },
    inference: { ...defaults.inference, ...data?.inference },
  }
}

const form = ref<Settings>(defaultSettings())

// Password visibility toggles
const showTokens = ref<Record<string, boolean>>({})

function toggleShow(key: string) {
  showTokens.value[key] = !showTokens.value[key]
}

onMounted(async () => {
  await store.fetch().catch(() => {})
  if (store.settings) {
    form.value = normalizeSettings(JSON.parse(JSON.stringify(store.settings)))
  }
})

async function save() {
  saving.value = true
  try {
    await store.save(form.value)
    router.push('/characters')
  } catch (e) {
    console.error('Save failed:', e)
  } finally {
    saving.value = false
  }
}

async function test() {
  testing.value = true
  testResult.value = null
  try {
    const res = await store.testConnection()
    testResult.value = res.status === 'ok' ? 'success' : 'error'
  } catch {
    testResult.value = 'error'
  } finally {
    testing.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-cv-base">
    <AppHeader showBack :breadcrumb="[t('settings.breadcrumbs.list'), t('settings.breadcrumbs.settings')]" />

    <main class="max-w-[800px] mx-auto px-8 py-10">
      <h1 class="cv-display-title text-xl text-cv-text mb-1">{{ t('settings.title') }}</h1>
      <p class="text-[13px] text-cv-text-muted mb-8">{{ t('settings.subtitle') }}</p>

      <div class="flex flex-col gap-6">
        <!-- Doubao -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">{{ t('settings.doubaoVoice') }}</h3>
          <label class="block mb-3">
            <span class="text-[13px] text-cv-text-secondary">{{ t('settings.doubaoApiKey') }}</span>
            <div class="relative mt-1.5">
              <input v-model="form.doubao.api_key" :type="showTokens['doubao_api_key'] ? 'text' : 'password'"
                     class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text focus:border-cv-accent focus:outline-none transition-all" />
              <button @click="toggleShow('doubao_api_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['doubao_api_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
          <label class="block mb-3">
            <span class="text-[13px] text-cv-text-secondary">{{ t('settings.doubaoAccessToken') }}</span>
            <div class="relative mt-1.5">
              <input v-model="form.doubao.access_token" :type="showTokens['doubao_token'] ? 'text' : 'password'"
                     class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text focus:border-cv-accent focus:outline-none transition-all" />
              <button @click="toggleShow('doubao_token')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['doubao_token'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
          <label class="block mb-3">
            <span class="text-[13px] text-cv-text-secondary">{{ t('settings.doubaoAppId') }}</span>
            <input v-model="form.doubao.app_id" class="mt-1.5 w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 text-sm text-cv-text focus:border-cv-accent focus:outline-none transition-all" />
          </label>
        </section>

        <!-- LiveKit -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">LiveKit (WebRTC)</h3>
          <label class="block mb-3">
            <span class="text-[13px] text-cv-text-secondary">URL</span>
            <input v-model="form.livekit.url" placeholder="wss://your-livekit-server.com"
                   class="mt-1.5 w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all" />
          </label>
          <div class="grid grid-cols-2 gap-4">
            <label class="block">
              <span class="text-[13px] text-cv-text-secondary">API Key</span>
              <input v-model="form.livekit.api_key" class="mt-1.5 w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 text-sm text-cv-text focus:border-cv-accent focus:outline-none transition-all" />
            </label>
            <label class="block">
              <span class="text-[13px] text-cv-text-secondary">API Secret</span>
              <div class="relative mt-1.5">
                <input v-model="form.livekit.api_secret" :type="showTokens['lk_secret'] ? 'text' : 'password'"
                       class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text focus:border-cv-accent focus:outline-none transition-all" />
                <button @click="toggleShow('lk_secret')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                  {{ showTokens['lk_secret'] ? t('common.hide') : t('common.show') }}
                </button>
              </div>
            </label>
          </div>
        </section>

        <!-- Qwen / DashScope -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Qwen / DashScope</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.dashscope_api_key"
                :type="showTokens['dashscope_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('dashscope_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['dashscope_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- OpenAI -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">OpenAI</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.openai_api_key"
                :type="showTokens['openai_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('openai_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['openai_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Atlas Cloud -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Atlas Cloud</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.atlascloud_api_key"
                :type="showTokens['atlascloud_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('atlascloud_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['atlascloud_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Cheaper Inference -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Cheaper Inference</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.cheaperinference_api_key"
                :type="showTokens['cheaperinference_key'] ? 'text' : 'password'"
                placeholder="ci_live_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('cheaperinference_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['cheaperinference_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- MartLLM -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">MartLLM</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.uberllm_api_key"
                :type="showTokens['uberllm_key'] ? 'text' : 'password'"
                placeholder="ull_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('uberllm_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['uberllm_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Runcrate -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Runcrate</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.runcrate_api_key"
                :type="showTokens['runcrate_key'] ? 'text' : 'password'"
                placeholder="rc_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('runcrate_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['runcrate_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Morse -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Morse</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.morse_api_key"
                :type="showTokens['morse_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('morse_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['morse_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- WorldRouter -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">WorldRouter</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.worldrouter_api_key"
                :type="showTokens['worldrouter_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('worldrouter_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['worldrouter_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Atlara -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Atlara</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.atlara_api_key"
                :type="showTokens['atlara_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('atlara_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['atlara_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Requesty -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Requesty</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.requesty_api_key"
                :type="showTokens['requesty_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('requesty_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['requesty_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Opper -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Opper</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.opper_api_key"
                :type="showTokens['opper_key'] ? 'text' : 'password'"
                placeholder="..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('opper_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['opper_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- bf16.ai -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">bf16.ai</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.bf16_api_key"
                :type="showTokens['bf16_key'] ? 'text' : 'password'"
                placeholder="sk-bf16-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('bf16_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['bf16_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Hopscotch -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Hopscotch</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.hopscotch_api_key"
                :type="showTokens['hopscotch_key'] ? 'text' : 'password'"
                placeholder="ub_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('hopscotch_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['hopscotch_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- AIGROW -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">AIGROW</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.aigrow_api_key"
                :type="showTokens['aigrow_key'] ? 'text' : 'password'"
                placeholder="API key"
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('aigrow_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['aigrow_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- TrustedRouter -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">TrustedRouter</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.trustedrouter_api_key"
                :type="showTokens['trustedrouter_key'] ? 'text' : 'password'"
                placeholder="sk-tr-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('trustedrouter_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['trustedrouter_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Anubis Router -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Anubis Router</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.anubis_router_api_key"
                :type="showTokens['anubis_router_key'] ? 'text' : 'password'"
                placeholder="API key"
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('anubis_router_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['anubis_router_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- HaryAI -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">HaryAI</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.haryai_api_key"
                :type="showTokens['haryai_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('haryai_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['haryai_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Voight -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Voight</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.voight_api_key"
                :type="showTokens['voight_key'] ? 'text' : 'password'"
                placeholder="vk_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('voight_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['voight_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Nodecode -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">Nodecode</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.nodecode_api_key"
                :type="showTokens['nodecode_key'] ? 'text' : 'password'"
                placeholder="sk-nc-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('nodecode_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['nodecode_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- AI API (aiapi.network) -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">AI API (aiapi.network)</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.aiapi_network_api_key"
                :type="showTokens['aiapi_network_key'] ? 'text' : 'password'"
                placeholder="aiapi_..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('aiapi_network_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['aiapi_network_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- QuickSilver Pro -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">QuickSilver Pro</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">API Key</span>
            <div class="relative mt-1.5">
              <input
                v-model="form.model_providers.quicksilverpro_api_key"
                :type="showTokens['quicksilverpro_key'] ? 'text' : 'password'"
                placeholder="sk-..."
                class="w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 pr-10 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all"
              />
              <button @click="toggleShow('quicksilverpro_key')" class="absolute right-3 top-1/2 -translate-y-1/2 text-cv-text-muted hover:text-cv-text cursor-pointer text-xs">
                {{ showTokens['quicksilverpro_key'] ? t('common.hide') : t('common.show') }}
              </button>
            </div>
          </label>
        </section>

        <!-- Inference -->
        <section class="bg-cv-surface border border-cv-border rounded-cv-lg p-6">
          <h3 class="text-sm font-semibold text-cv-text mb-4">{{ t('settings.inferenceConnection') }}</h3>
          <label class="block">
            <span class="text-[13px] text-cv-text-secondary">{{ t('settings.grpcAddress') }}</span>
            <input v-model="form.inference.grpc_addr" placeholder="localhost:50051"
                   class="mt-1.5 w-full h-[42px] bg-cv-elevated border border-cv-border rounded-cv-md px-4 text-sm text-cv-text placeholder:text-cv-text-muted focus:border-cv-accent focus:outline-none transition-all" />
          </label>
        </section>

        <!-- Actions -->
        <div class="flex items-center justify-end gap-3 pb-4">
          <span v-if="testResult" class="text-sm" :class="testResult === 'success' ? 'text-cv-success' : 'text-cv-danger'">
            {{ testResult === 'success' ? t('settings.connectionSuccess') : t('settings.connectionFailed') }}
          </span>
          <button @click="test" :disabled="testing"
                  class="cv-pi-button disabled:opacity-40">
            {{ testing ? t('settings.testing') : t('settings.testConnection') }}
          </button>
          <button @click="save" :disabled="saving"
                  class="cv-pi-button cv-pi-button--primary disabled:opacity-40">
            {{ saving ? t('common.saving') : t('common.save') }}
          </button>
        </div>
      </div>
    </main>
  </div>
</template>
