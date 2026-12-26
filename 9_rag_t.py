{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "gpuType": "T4",
      "authorship_tag": "ABX9TyPH4N+Zqm4/JmefK83W7vup",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    },
    "accelerator": "GPU"
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/cdjcys35/BayesEcon/blob/master/9_rag_t.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "f25e3e6a",
        "outputId": "aed923c7-a6b5-426a-dedc-fbd2a9bc5e24"
      },
      "source": [
        "%%bash\n",
        "pip install streamlit langchain-openai langchain-core"
      ],
      "execution_count": 1,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Collecting streamlit\n",
            "  Downloading streamlit-1.69.0-py3-none-any.whl.metadata (14 kB)\n",
            "Collecting langchain-openai\n",
            "  Downloading langchain_openai-1.8.11-py3-none-any.whl.metadata (3.5 kB)\n",
            "Requirement already satisfied: langchain-core in /usr/local/lib/python3.13/dist-packages (1.9.5)\n",
            "Requirement already satisfied: altair!=5.4.0,!=5.4.1,<7,>=5.0.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (6.4.0)\n",
            "Requirement already satisfied: click<9,>=7.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (8.5.1)\n",
            "Requirement already satisfied: numpy<3,>=1.25.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (2.4.6)\n",
            "Requirement already satisfied: packaging>=20 in /usr/local/lib/python3.13/dist-packages (from streamlit) (26.4)\n",
            "Requirement already satisfied: pandas<4,>=1.5.3 in /usr/local/lib/python3.13/dist-packages (from streamlit) (2.2.3)\n",
            "Requirement already satisfied: pillow<14,>=9.2.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (13.0.0)\n",
            "Collecting pydeck<1,>=0.8.0b4 (from streamlit)\n",
            "  Downloading pydeck-0.9.4-py2.py3-none-any.whl.metadata (4.2 kB)\n",
            "Requirement already satisfied: protobuf<8,>=5.26.1 in /usr/local/lib/python3.13/dist-packages (from streamlit) (6.33.6)\n",
            "Requirement already satisfied: pyarrow!=25.0.0,<27,>=12.0.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (23.0.1)\n",
            "Requirement already satisfied: requests<3,>=2.27 in /usr/local/lib/python3.13/dist-packages (from streamlit) (2.34.2)\n",
            "Requirement already satisfied: typing-extensions<5,>=4.10.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (4.16.0)\n",
            "Requirement already satisfied: starlette<2,>=0.46.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (1.10.0)\n",
            "Requirement already satisfied: uvicorn<1,>=0.30.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (0.58.0)\n",
            "Requirement already satisfied: anyio<5,>=4.0.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (4.16.0)\n",
            "Requirement already satisfied: python-multipart<1,>=0.0.10 in /usr/local/lib/python3.13/dist-packages (from streamlit) (0.0.34)\n",
            "Requirement already satisfied: websockets<18,>=12.0.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (15.0.1)\n",
            "Requirement already satisfied: itsdangerous<3,>=2.1.2 in /usr/local/lib/python3.13/dist-packages (from streamlit) (2.2.0)\n",
            "Requirement already satisfied: watchdog<8,>=2.2.0 in /usr/local/lib/python3.13/dist-packages (from streamlit) (7.1.1)\n",
            "Requirement already satisfied: jinja2 in /usr/local/lib/python3.13/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (3.1.6)\n",
            "Requirement already satisfied: jsonschema>=4.18.0 in /usr/local/lib/python3.13/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (4.26.0)\n",
            "Requirement already satisfied: narwhals>=2.4.0 in /usr/local/lib/python3.13/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (2.31.0)\n",
            "Requirement already satisfied: idna>=2.8 in /usr/local/lib/python3.13/dist-packages (from anyio<5,>=4.0.0->streamlit) (3.22)\n",
            "Requirement already satisfied: python-dateutil>=2.8.2 in /usr/local/lib/python3.13/dist-packages (from pandas<4,>=1.5.3->streamlit) (2.9.0.post0)\n",
            "Requirement already satisfied: pytz>=2020.1 in /usr/local/lib/python3.13/dist-packages (from pandas<4,>=1.5.3->streamlit) (2025.2)\n",
            "Requirement already satisfied: tzdata>=2022.7 in /usr/local/lib/python3.13/dist-packages (from pandas<4,>=1.5.3->streamlit) (2026.6)\n",
            "Requirement already satisfied: charset_normalizer<4,>=2 in /usr/local/lib/python3.13/dist-packages (from requests<3,>=2.27->streamlit) (3.4.9)\n",
            "Requirement already satisfied: urllib3<3,>=1.26 in /usr/local/lib/python3.13/dist-packages (from requests<3,>=2.27->streamlit) (2.8.1)\n",
            "Requirement already satisfied: certifi>=2023.5.7 in /usr/local/lib/python3.13/dist-packages (from requests<3,>=2.27->streamlit) (2026.11.20)\n",
            "Requirement already satisfied: h11>=0.8 in /usr/local/lib/python3.13/dist-packages (from uvicorn<1,>=0.30.0->streamlit) (0.16.0)\n",
            "Requirement already satisfied: openai>=2.45.0 in /usr/local/lib/python3.13/dist-packages (from langchain-openai) (2.54.0)\n",
            "Requirement already satisfied: tiktoken>=0.7.0 in /usr/local/lib/python3.13/dist-packages (from langchain-openai) (0.14.0)\n",
            "Requirement already satisfied: httpx>=0.23.0 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (0.29.0)\n",
            "Requirement already satisfied: jsonpatch>=1.33.0 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (1.49)\n",
            "Requirement already satisfied: jsonpointer>=1.9 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (3.12)\n",
            "Requirement already satisfied: langchain-protocol>=0.0.22 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (0.0.22)\n",
            "Requirement already satisfied: langsmith<1.0.0,>=0.16.12 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (0.17.0)\n",
            "Requirement already satisfied: pydantic<3.0.0,>=2.7.4 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (2.14.4)\n",
            "Requirement already satisfied: pyyaml>=5.3.0 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (6.0.5)\n",
            "Requirement already satisfied: tenacity!=8.4.0,>=8.1.0 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (9.1.4)\n",
            "Requirement already satisfied: uuid-utils>=0.12.0 in /usr/local/lib/python3.13/dist-packages (from langchain-core) (0.20.0)\n",
            "Requirement already satisfied: distro<2,>=1.7.0 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (1.9.0)\n",
            "Requirement already satisfied: httpx2<3,>=2 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (2.18.1)\n",
            "Requirement already satisfied: meteorjson>=3.13.0 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (3.13.0)\n",
            "Requirement already satisfied: requests-toolbelt>=1.0.0 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (1.0.0)\n",
            "Requirement already satisfied: sniffio in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (1.3.1)\n",
            "Requirement already satisfied: xxhash>=3.0.0 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (4.1.0)\n",
            "Requirement already satisfied: zstandard>=0.23.0 in /usr/local/lib/python3.13/dist-packages (from langsmith<1.0.0,>=0.16.12->langchain-core) (0.26.0)\n",
            "Requirement already satisfied: httpcore2==2.18.1 in /usr/local/lib/python3.13/dist-packages (from httpx2<3,>=2->langsmith<1.0.0,>=0.16.12->langchain-core) (2.18.1)\n",
            "Requirement already satisfied: truststore>=0.10 in /usr/local/lib/python3.13/dist-packages (from httpx2<3,>=2->langsmith<1.0.0,>=0.16.12->langchain-core) (0.10.5)\n",
            "Requirement already satisfied: annotated-types>=0.6.0 in /usr/local/lib/python3.13/dist-packages (from pydantic<3.0.0,>=2.7.4->langchain-core) (0.8.0)\n",
            "Requirement already satisfied: pydantic-core==2.50.5 in /usr/local/lib/python3.13/dist-packages (from pydantic<3.0.0,>=2.7.4->langchain-core) (2.50.5)\n",
            "Requirement already satisfied: typing-inspection>=0.4.4 in /usr/local/lib/python3.13/dist-packages (from pydantic<3.0.0,>=2.7.4->langchain-core) (0.4.5)\n",
            "Requirement already satisfied: httpcore==1.* in /usr/local/lib/python3.13/dist-packages (from httpx>=0.23.0->langchain-core) (1.0.9)\n",
            "Requirement already satisfied: MarkupSafe>=2.0 in /usr/local/lib/python3.13/dist-packages (from jinja2->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (3.0.4)\n",
            "Requirement already satisfied: attrs>=22.2.0 in /usr/local/lib/python3.13/dist-packages (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (26.1.0)\n",
            "Requirement already satisfied: jsonschema-specifications>=2023.03.6 in /usr/local/lib/python3.13/dist-packages (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (2025.9.1)\n",
            "Requirement already satisfied: referencing>=0.28.4 in /usr/local/lib/python3.13/dist-packages (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (0.37.0)\n",
            "Requirement already satisfied: rpds-py>=0.25.0 in /usr/local/lib/python3.13/dist-packages (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit) (2026.9.1)\n",
            "Requirement already satisfied: jiter<1,>=0.10.0 in /usr/local/lib/python3.13/dist-packages (from openai>=2.45.0->langchain-openai) (0.20.1)\n",
            "Requirement already satisfied: tqdm>4 in /usr/local/lib/python3.13/dist-packages (from openai>=2.45.0->langchain-openai) (4.67.3)\n",
            "Requirement already satisfied: six>=1.5 in /usr/local/lib/python3.13/dist-packages (from python-dateutil>=2.8.2->pandas<4,>=1.5.3->streamlit) (1.17.0)\n",
            "Requirement already satisfied: regex in /usr/local/lib/python3.13/dist-packages (from tiktoken>=0.7.0->langchain-openai) (2025.11.3)\n",
            "Downloading streamlit-1.69.0-py3-none-any.whl (11.6 MB)\n",
            "   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 11.6/11.6 MB 124.4 MB/s  0:00:00\n",
            "Downloading pydeck-0.9.4-py2.py3-none-any.whl (13.1 MB)\n",
            "   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 13.1/13.1 MB 150.1 MB/s  0:00:00\n",
            "Downloading langchain_openai-1.8.11-py3-none-any.whl (162 kB)\n",
            "Installing collected packages: pydeck, streamlit, langchain-openai\n",
            "\n",
            "Successfully installed langchain-openai-1.8.11 pydeck-0.9.4 streamlit-1.69.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "9164c922",
        "outputId": "28714cc4-9a05-498b-a4c2-c539d18d9f63"
      },
      "source": [
        "%%writefile retriever.py\n",
        "import os\n",
        "from langchain_openai import ChatOpenAI, OpenAIEmbeddings\n",
        "from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder\n",
        "from langchain_core.output_parsers import StrOutputParser\n",
        "from langchain_core.runnables import RunnablePassthrough\n",
        "\n",
        "# OpenAi API 키 설정이 필요한 경우 사용하세요 (혹은 Colab userdata 등)\n",
        "# os.environ[\"OPENAI_API_KEY\"] = \"your-api-key\"\n",
        "\n",
        "llm = ChatOpenAI(model=\"gpt-4o-mini\")\n",
        "\n",
        "# 1. 문서 답변을 위한 체인 (document_chain) 정의\n",
        "document_prompt = ChatPromptTemplate.from_messages([\n",
        "    (\"system\", \"제공된 문서를 참고하여 사용자의 질문에 답하세요.\\n\\n[문서]\\n{context}\"),\n",
        "    MessagesPlaceholder(variable_name=\"messages\"),\n",
        "])\n",
        "document_chain = document_prompt | llm | StrOutputParser()\n",
        "\n",
        "# 2. 쿼리 확장을 위한 체인 (query_augmentation_chain) 정의\n",
        "query_prompt = ChatPromptTemplate.from_messages([\n",
        "    (\"system\", \"사용자의 대화 내역과 현재 검색 요구를 기반으로 검색엔진에 입력할 최적의 검색 쿼리를 한 문장으로 생성하세요.\"),\n",
        "    MessagesPlaceholder(variable_name=\"messages\"),\n",
        "    (\"human\", \"현재 검색어: {query}\")\n",
        "])\n",
        "query_augmentation_chain = query_prompt | llm | StrOutputParser()\n",
        "\n",
        "# 3. 문서 검색을 위한 가상의 Retriever 정의\n",
        "# 실제 프로젝트에서는 VectorStore(Chroma, FAISS 등)를 연동해 Retriever를 만들어야 합니다.\n",
        "# 여기서는 임시 Mock Retriever를 설정해 둡니다.\n",
        "class MockRetriever:\n",
        "    def invoke(self, query: str):\n",
        "        print(f\"[Retriever 로그] '{query}' 검색 중...\")\n",
        "        # 임시 문서 데이터 반환\n",
        "        class MockDocument:\n",
        "            def __init__(self):\n",
        "                self.page_content = \"서울시 도시 계획 및 개발 정책에 관한 기본 가이드라인 문서 내용입니다.\"\n",
        "                self.metadata = {\"source\": \"서울시_도시계획_기본법.pdf\", \"page\": 1}\n",
        "            def __str__(self):\n",
        "                return f\"source: {self.metadata['source']}, content: {self.page_content[:20]}...\"\n",
        "        return [MockDocument()]\n",
        "\n",
        "retriever = MockRetriever()"
      ],
      "execution_count": 2,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Writing retriever.py\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import streamlit as st\n",
        "from langchain_openai import ChatOpenAI\n",
        "from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage\n",
        "import retriever\n",
        "\n",
        "\n",
        "# 모델 초기화\n",
        "llm = ChatOpenAI(model=\"gpt-4o-mini\")\n",
        "\n",
        "# 사용자의 메시지 처리하기 위한 함수\n",
        "def get_ai_response(messages, docs):\n",
        "    response = retriever.document_chain.stream({\n",
        "        \"messages\": messages,\n",
        "        \"context\": docs\n",
        "    })\n",
        "\n",
        "    for chunk in response:\n",
        "        yield chunk\n",
        "\n",
        "# Streamlit 앱\n",
        "st.title(\"💬 GPT-4o Langchain Chat\")\n",
        "\n",
        "# 스트림릿 session_state에 메시지 저장\n",
        "if \"messages\" not in st.session_state:\n",
        "    st.session_state[\"messages\"] = [\n",
        "        SystemMessage(\"너는 문서에 기반해 답변하는 도시 정책 전문가야 \"),\n",
        "        AIMessage(\"How can I help you?\")\n",
        "    ]\n",
        "\n",
        "# 스트림릿 화면에 메시지 출력\n",
        "for msg in st.session_state.messages:\n",
        "    if msg.content:\n",
        "        if isinstance(msg, SystemMessage):\n",
        "            st.chat_message(\"system\").write(msg.content)\n",
        "        elif isinstance(msg, AIMessage):\n",
        "            st.chat_message(\"assistant\").write(msg.content)\n",
        "        elif isinstance(msg, HumanMessage):\n",
        "            st.chat_message(\"user\").write(msg.content)\n",
        "\n",
        "# 사용자 입력 처리\n",
        "if prompt := st.chat_input():\n",
        "    st.chat_message(\"user\").write(prompt) # 사용자 메시지 출력\n",
        "    st.session_state.messages.append(HumanMessage(prompt)) # 사용자 메시지 저장\n",
        "\n",
        "    augmented_query = retriever.query_augmentation_chain.invoke({\n",
        "        \"messages\": st.session_state[\"messages\"],\n",
        "        \"query\": prompt,\n",
        "    })\n",
        "    print(\"augmented_query\\t\", augmented_query)\n",
        "\n",
        "    # 관련 문서 검색\n",
        "    print(\"관련 문서 검색\")\n",
        "    docs = retriever.retriever.invoke(f\"{prompt}\\n{augmented_query}\")\n",
        "\n",
        "    for doc in docs:\n",
        "        print('---------------')\n",
        "        print(doc)\n",
        "        with st.expander(f\"**문서:** {doc.metadata.get('source', '알 수 없음')}\"):\n",
        "            # 파일명과 페이지 정보 표시\n",
        "            st.write(f\"**page:**{doc.metadata.get('page', '')}\")\n",
        "            st.write(doc.page_content)\n",
        "    print(\"===============\")\n",
        "\n",
        "    with st.spinner(f\"AI가 답변을 준비 중입니다... '{augmented_query}'\"):\n",
        "        response = get_ai_response(st.session_state[\"messages\"], docs)\n",
        "        result = st.chat_message(\"assistant\").write_stream(response) # AI 메시지 출력\n",
        "    st.session_state[\"messages\"].append(AIMessage(result)) # AI 메시지 저장\n"
      ],
      "metadata": {
        "id": "pcCDAC-h7C29"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "b372e959",
        "outputId": "a1973fe1-e3c6-4d8d-da27-03af5efe2203"
      },
      "source": [
        "code = \"\"\"import os\n",
        "from langchain_openai import ChatOpenAI, OpenAIEmbeddings\n",
        "from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder\n",
        "from langchain_core.output_parsers import StrOutputParser\n",
        "from langchain_core.runnables import RunnablePassthrough\n",
        "\n",
        "llm = ChatOpenAI(model=\"gpt-4o-mini\")\n",
        "\n",
        "# 1. 문서 답변을 위한 체인 (document_chain) 정의\n",
        "document_prompt = ChatPromptTemplate.from_messages([\n",
        "    (\"system\", \"제공된 문서를 참고하여 사용자의 질문에 답하세요.\\\\n\\\\n[문서]\\\\n{context}\"),\n",
        "    MessagesPlaceholder(variable_name=\"messages\"),\n",
        "])\n",
        "document_chain = document_prompt | llm | StrOutputParser()\n",
        "\n",
        "# 2. 쿼리 확장을 위한 체인 (query_augmentation_chain) 정의\n",
        "query_prompt = ChatPromptTemplate.from_messages([\n",
        "    (\"system\", \"사용자의 대화 내역과 현재 검색 요구를 기반으로 검색엔진에 입력할 최적의 검색 쿼리를 한 문장으로 생성하세요.\"),\n",
        "    MessagesPlaceholder(variable_name=\"messages\"),\n",
        "    (\"human\", \"현재 검색어: {query}\")\n",
        "])\n",
        "query_augmentation_chain = query_prompt | llm | StrOutputParser()\n",
        "\n",
        "# 3. 문서 검색을 위한 가상의 Retriever 정의\n",
        "class MockRetriever:\n",
        "    def invoke(self, query: str):\n",
        "        print(f\"[Retriever 로그] '{query}' 검색 중...\")\n",
        "        class MockDocument:\n",
        "            def __init__(self):\n",
        "                self.page_content = \"서울시 도시 계획 및 개발 정책에 관한 기본 가이드라인 문서 내용입니다.\"\n",
        "                self.metadata = {\"source\": \"서울시_도시계획_기본법.pdf\", \"page\": 1}\n",
        "            def __str__(self):\n",
        "                return f\"source: {self.metadata['source']}, content: {self.page_content[:20]}...\"\n",
        "        return [MockDocument()]\n",
        "\n",
        "retriever = MockRetriever()\n",
        "\"\"\"\n",
        "\n",
        "with open('retriever.py', 'w', encoding='utf-8') as f:\n",
        "    f.write(code)\n",
        "\n",
        "print(\"retriever.py 파일이 성공적으로 작성되었습니다!\")"
      ],
      "execution_count": 5,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "retriever.py 파일이 성공적으로 작성되었습니다!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "PIl7dDcr7C69"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}