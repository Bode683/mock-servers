# OpenWISP Mock Servers Ecosystem

Welcome to the **OpenWISP Mock Servers** repository. This project provides three different implementations of mock servers for the OpenWISP API, each with its own strengths and use cases.

Whether you're developing a frontend, running integration tests, or exploring the OpenWISP API, you'll find a suitable mock server here.

## 🚀 Quick Recommendation

**For most users: Use [Prism (Stoplight)](./openwisp-prism-server/) ⭐**
- ✅ All 115 endpoints work out-of-the-box.
- ✅ Zero configuration needed.
- ✅ Perfect OpenAPI compliance.

---

## 📂 Overview of Servers

| Server | Port | Best For | Status |
| :--- | :--- | :--- | :--- |
| **[Prism](./openwisp-prism-server/)** | `4010` | Frontend Dev & Prototyping | ✅ Fully Working (115/115 endpoints) |
| **[WireMock](./openwisp-mock-server/)** | `8080` | Custom Scenarios & Edge Cases | ✅ Working (Example mappings) |
| **[MockServer](./openwisp-mockserver/)** | `1080` | Request Verification & UI | ⚠️ Partial (Manual expectations) |

---

## 📊 Feature Comparison

| Feature | Prism ⭐ | WireMock | MockServer |
|---------|-------|----------|------------|
| **OpenAPI Auto-Mock** | ✅ Perfect | ❌ No | ⚠️ Limited |
| **Setup Time** | 1 min | 10 min | 15 min |
| **Request Validation** | ✅ Yes | ❌ No | ✅ Yes |
| **Web Dashboard** | ❌ No | ❌ No | ✅ Yes |
| **Dynamic Responses** | ✅ Auto | ✅ Templates | ✅ Templates |
| **Learning Curve** | Easy | Medium | Hard |

---

## 🛠️ Getting Started

### 1. Stoplight Prism (Recommended)
Native OpenAPI support. Reads the spec directly and provides realistic mock data.

```bash
cd openwisp-prism-server
make start
```

### 2. WireMock
Flexible mappings and template-based responses. Great for specific test cases.

```bash
cd openwisp-mock-server
make start
```

### 3. MockServer
Includes a web dashboard and powerful request verification features.

```bash
cd openwisp-mockserver
make start
```

---

## 🧪 Testing the APIs

Once a server is running, you can test it using `curl` or the provided test scripts:

#### Prism (Port 4010)
```bash
curl -H "Authorization: Bearer test" http://localhost:4010/controller/device/
```

#### WireMock (Port 8080)
```bash
curl http://localhost:8080/api/v1/monitoring/dashboard/
```

#### MockServer (Port 1080)
Visit the dashboard: [http://localhost:1080/mockserver/dashboard](http://localhost:1080/mockserver/dashboard)

---

## 📖 Detailed Comparison

For a deep dive into the differences, pros, and cons of each implementation, please refer to the [MOCK_SERVERS_COMPARISON.md](./MOCK_SERVERS_COMPARISON.md) file.

---

## 📄 License

This project is part of the OpenWISP ecosystem. Please refer to the individual server directories for specific licenses and documentation.
