import React from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Login from "./pages/Login";
import ProductCatalog from "./pages/ProductCatalog";
import ProductDetail from "./pages/ProductDetail";
import ITToolsPage from "./pages/ITToolsPage";
import HRPortal from "./pages/HRPortal";
import DocumentManager from "./pages/DocumentManager";
import ProfileUpload from "./pages/ProfileUpload";
import Profile from "./pages/Profile";
import Transfer from "./pages/Transfer";
import AdminPanel from "./components/Admin_panel";
import VulnerabilityDocs from "./pages/VulnerabilityDocs";

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50 p-4">
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/" element={<Navigate to="/products" replace />} />
          <Route path="/products" element={<ProductCatalog />} />
          <Route path="/product/:id" element={<ProductDetail />} />
          <Route path="/transfer" element={<Transfer />} />
          <Route path="/it-tools" element={<ITToolsPage />} />
          <Route path="/admin" element={<AdminPanel />} />
          <Route path="/vulnerabilities" element={<VulnerabilityDocs />} />
          <Route
            path="/docs"
            element={<Navigate to="/vulnerabilities" replace />}
          />
          <Route
            path="/VulnerabilityDocs.jsx"
            element={<Navigate to="/vulnerabilities" replace />}
          />
          <Route path="/hr" element={<HRPortal />} />
          <Route path="/hr/documents" element={<DocumentManager />} />
          <Route path="/hr/profile-upload" element={<ProfileUpload />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="*" element={<Navigate to="/products" replace />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
