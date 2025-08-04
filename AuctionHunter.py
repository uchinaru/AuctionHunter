from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
import time


class LeilaoCaixaGov:

    def __init__(self):
        self.SITE = "https://venda-imoveis.caixa.gov.br/sistema/busca-imovel.asp?sltTipoBusca=imoveis"
        self.DELAY = 2
        self.FAIXA_VALOR_1 = "Até R$100.000,00"
        self.FAIXA_VALOR_2 = "De R$100.000,01 até R$200.000,00"
        self.FAIXA_VALOR_3 = "De R$200.000,01 até R$400.000,00"
        self.FAIXA_VALOR_4 = "De R$400.000,01 até R$750.000,00"
        self.FAIXA_VALOR_5 = "Acima de R$750.000,00"
        self.OPCAO_SELECIONE = "Selecione"
        self.ESTADO_SP = "SP"
        self.CATEGORIA_VENDA_DIRETA_ON = "Venda Direta Online"
        self.IMOVEL_CASA = "Casa"

        chrome_options = Options()
        # chrome_options.add_argument("--headless")  # Com essa opção ativa vai rodar o navegador sem opção grafica!

        self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)
        self.driver.get(self.SITE)

    def preencherOpcoesLocalidade(self):

        estados = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.NAME, 'cmb_estado')))
        estado = Select(estados)
        estado.select_by_visible_text(self.ESTADO_SP)

        time.sleep(self.DELAY)
        cidades = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.NAME, 'cmb_cidade')))
        cidade = Select(cidades)
        cidade.select_by_visible_text(self.OPCAO_SELECIONE)

        time.sleep(self.DELAY)
        modalidades = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.NAME, 'cmb_modalidade')))
        modalidade = Select(modalidades)
        modalidade.select_by_visible_text(self.CATEGORIA_VENDA_DIRETA_ON)

        time.sleep(self.DELAY)
        btn_proximo = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'btn_next0')))
        btn_proximo.click()

    def preencherOpcoesDeImoveis(self):
        time.sleep(self.DELAY)
        tipo_imoveis = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'cmb_tp_imovel')))
        tipo_imovel = Select(tipo_imoveis)
        tipo_imovel.select_by_visible_text(self.IMOVEL_CASA)

        # time.sleep(self.DELAY)
        # quartos = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'cmb_quartos')))
        # quarto = Select(quartos)
        # quarto.select_by_visible_text(self.OPCAO_SELECIONE)

        # time.sleep(self.DELAY)
        # garagems = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'cmb_vg_garagem')))
        # garagem = Select(garagems)
        # garagem.select_by_visible_text(self.OPCAO_SELECIONE)

        # time.sleep(self.DELAY)
        # area_utils = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'cmb_area_util')))
        # area_util = Select(area_utils)
        # area_util.select_by_visible_text(self.OPCAO_SELECIONE)

        # time.sleep(self.DELAY)
        # faixa_vlrs = WebDriverWait(self.driver, 15).until(ec.presence_of_ele                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                ment_located((By.ID, 'cmb_faixa_vlr')))
        # faixa_vlr = Select(faixa_vlrs)
        # faixa_vlr.select_by_visible_text(self.OPCAO_SELECIONE)

        btn_proximo = WebDriverWait(self.driver, 15).until(ec.presence_of_element_located((By.ID, 'btn_next1')))
        btn_proximo.click()

    def loadImoveis(self):

        try:

            # Aguardando o elemento ficar visivel na pagina que é lenta demais em php pqp..
            WebDriverWait(self.driver, 15).until(ec.visibility_of_element_located(
                (By.CSS_SELECTOR, "#listaimoveispaginacao ul.control-group.no-bullets")))

            listaImoveis = self.driver.find_element(By.ID, "listaimoveispaginacao")

            imoveis = listaImoveis.find_elements(By.CSS_SELECTOR, "ul.control-group.no-bullets")

            if imoveis.__len__() != 0:

                for imovel in imoveis:
                    print(imovel.text)

            else:
                print("Lista de imoveis zeradas")

        except:

            print("Erro ao buscar os imoveis.")


LCG = LeilaoCaixaGov()
LCG.preencherOpcoesLocalidade()
LCG.preencherOpcoesDeImoveis()
LCG.loadImoveis()
time.sleep(3000000)
