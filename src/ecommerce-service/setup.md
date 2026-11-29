```bash
D:\ecom-agent-v2\src\ecommerce-service>call docker compose up -d
[+] up 1/9
 ✔ Image pgvector/pgvector:pg16 Pulled                                                                                                                                                                      38.9s
#1 [internal] load local bake definitions
#1 reading from stdin 591B done
#1 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 transferring dockerfile: 772B done
#2 DONE 0.0s

#3 [internal] load metadata for docker.1ms.run/library/python:3.12-slim
#3 DONE 7.3s

#4 [internal] load .dockerignore
#4 transferring context: 76B done
#4 DONE 0.0s

#5 [internal] load build context
#5 transferring context: 73.36kB 0.0s done
#5 DONE 0.0s

#6 [1/6] FROM docker.1ms.run/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
#6 resolve docker.1ms.run/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016 0.0s done
#6 sha256:286d8c291daa64125703b22c3d009462bcae0b630eaa16ad5b934502c4917233 0B / 248B 0.2s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 0B / 12.12MB 0.2s
#6 sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6 0B / 1.29MB 0.2s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 0B / 29.84MB 0.2s
#6 sha256:286d8c291daa64125703b22c3d009462bcae0b630eaa16ad5b934502c4917233 248B / 248B 1.3s done
#6 sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6 1.05MB / 1.29MB 3.6s
#6 sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6 1.29MB / 1.29MB 4.1s done
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 0B / 12.12MB 5.3s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 1.05MB / 29.84MB 5.3s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 1.05MB / 12.12MB 6.3s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 3.15MB / 29.84MB 7.4s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 1.05MB / 12.12MB 11.4s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 5.24MB / 29.84MB 11.3s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 2.10MB / 12.12MB 12.2s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 7.34MB / 29.84MB 14.7s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 3.15MB / 12.12MB 17.1s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 8.39MB / 29.84MB 19.8s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 4.19MB / 12.12MB 21.2s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 5.24MB / 12.12MB 24.6s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 10.49MB / 29.84MB 24.6s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 6.29MB / 12.12MB 27.9s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 12.58MB / 29.84MB 29.0s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 7.34MB / 12.12MB 32.0s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 13.63MB / 29.84MB 34.1s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 8.39MB / 12.12MB 35.6s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 14.68MB / 29.84MB 39.1s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 8.39MB / 12.12MB 40.7s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 9.44MB / 12.12MB 43.0s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 15.73MB / 29.84MB 44.2s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 9.44MB / 12.12MB 48.1s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 16.78MB / 29.84MB 49.3s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 10.49MB / 12.12MB 49.8s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 17.83MB / 29.84MB 54.3s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 10.49MB / 12.12MB 54.9s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 11.53MB / 12.12MB 56.7s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 19.92MB / 29.84MB 57.3s
#6 sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 12.12MB / 12.12MB 60.0s done
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 20.97MB / 29.84MB 62.4s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 23.07MB / 29.84MB 64.0s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 25.17MB / 29.84MB 66.4s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 27.26MB / 29.84MB 69.0s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 29.36MB / 29.84MB 70.5s
#6 sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 29.84MB / 29.84MB 70.7s done
#6 extracting sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861
#6 extracting sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 0.8s done
#6 DONE 71.6s

#6 [1/6] FROM docker.1ms.run/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
#6 extracting sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6 0.1s done
#6 extracting sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712
#6 extracting sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 0.4s done
#6 DONE 72.1s

#6 [1/6] FROM docker.1ms.run/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
#6 extracting sha256:286d8c291daa64125703b22c3d009462bcae0b630eaa16ad5b934502c4917233 0.0s done
#6 DONE 72.1s

#7 [2/6] WORKDIR /app
#7 DONE 0.1s

#8 [3/6] RUN pip install uv -i https://mirrors.aliyun.com/pypi/simple/
#8 1.712 Looking in indexes: https://mirrors.aliyun.com/pypi/simple/
#8 2.370 Collecting uv
#8 2.393   Downloading https://mirrors.aliyun.com/pypi/packages/8b/99/fad906311e48fce22e4db71ee4c3df29bdb17b29eb36878f52b8dcd79237/uv-0.13.10-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (17.7 MB)
#8 7.626      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 17.7/17.7 MB 3.3 MB/s eta 0:00:00
#8 7.653 Installing collected packages: uv
#8 7.887 Successfully installed uv-0.13.10
#8 7.888 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
#8 8.032
#8 8.032 [notice] A new release of pip is available: 25.0.1 -> 26.3
#8 8.032 [notice] To update, run: pip install --upgrade pip
#8 DONE 8.2s

#9 [4/6] COPY pyproject.toml uv.lock ./
#9 DONE 0.0s

#10 [5/6] RUN uv sync --frozen --no-dev
#10 0.349 Using CPython 3.12.16 interpreter at: /usr/local/bin/python3
#10 0.349 Creating virtual environment at: .venv
#10 0.748 Downloading pydantic-core (2.0MiB)
#10 0.749 Downloading uvloop (4.2MiB)
#10 0.751 Downloading psycopg-binary (4.9MiB)
#10 0.761 Downloading sqlalchemy (3.2MiB)
#10 4.536  Downloaded pydantic-core
#10 5.762  Downloaded sqlalchemy
#10 6.710  Downloaded uvloop
#10 6.866  Downloaded psycopg-binary
#10 6.867 Prepared 25 packages in 6.51s
#10 6.937 Installed 25 packages in 70ms
#10 6.937  + annotated-doc==0.0.5
#10 6.937  + annotated-types==0.8.0
#10 6.937  + anyio==4.14.2
#10 6.937  + click==8.4.2
#10 6.938  + fastapi==0.140.13
#10 6.938  + greenlet==3.5.4
#10 6.938  + h11==0.16.0
#10 6.938  + httptools==0.8.0
#10 6.938  + idna==3.18
#10 6.938  + psycopg==3.3.4
#10 6.938  + psycopg-binary==3.3.4
#10 6.938  + pydantic==2.13.4
#10 6.938  + pydantic-core==2.46.4
#10 6.938  + pydantic-settings==2.14.2
#10 6.938  + pyjwt==2.13.0
#10 6.938  + python-dotenv==1.2.2
#10 6.938  + pyyaml==6.0.3
#10 6.938  + sqlalchemy==2.0.51
#10 6.938  + starlette==1.3.1
#10 6.938  + typing-extensions==4.16.0
#10 6.938  + typing-inspection==0.4.2
#10 6.938  + uvicorn==0.52.0
#10 6.938  + uvloop==0.22.1
#10 6.938  + watchfiles==1.2.0
#10 6.938  + websockets==16.1.1
#10 DONE 7.0s

#11 [6/6] COPY . .
#11 DONE 0.1s

#12 exporting to image
#12 exporting layers
#12 exporting layers 3.1s done
#12 exporting manifest sha256:195e0e1c89c924e2d82d57cf465abee5dbf7ea0bf442da03f7efaec36e9d710b 0.0s done
#12 exporting config sha256:87957681d7bd0db3a1efc426abada272b33cfaa2c8deec10ed10a3d163635d6b 0.0s done
#12 exporting attestation manifest sha256:ae6e40290b3b6f0c43576b46625caf5ca5ad3ee4eade8abab3f36448f3898f2b 0.0s done
#12 exporting manifest list sha256:bf34ceb3e15ecd677069d226b31d9f44c83622d448b3b15a188c2ac98d7bfc03 done
#12 naming to docker.io/library/ecommerce-customer-service-app:latest done
#12 unpacking to docker.io/library/ecommerce-customer-service-app:latest
#12 unpacking to docker.io/library/ecommerce-customer-service-app:latest 0.7s done
#12 DONE 3.9s

#13 resolving provenance for metadata file
#13 DONE 0.0s
[+] up 7/7
 ✔ Image ecommerce-customer-service-app                    Built                                                                                                                                            11.3s
 ✔ Volume ecommerce-customer-service_ecommerce_cs_redis    Created                                                                                                                                           0.0s
 ✔ Network ecommerce-customer-service_default              Created                                                                                                                                           0.0s
 ✔ Volume ecommerce-customer-service_ecommerce_cs_postgres Created                                                                                                                                           0.0s
 ✔ Container ecommerce-cs-postgres                         Healthy                                                                                                                                           5.6s
 ✔ Container ecommerce-cs-redis                            Healthy                                                                                                                                          10.1s
 ✔ Container ecommerce-app                                 Started                                                                                                                                          10.3s

```