import React, { useState } from "react";
import axios from "axios";

export default function AdminPanel() {
  const [userId, setUserId] = useState("");
  const [confirm, setConfirm] = useState(false);
  const [sleepTime, setSleepTime] = useState(1);
  const [result, setResult] = useState("");
  const [resultType, setResultType] = useState(""); // 'success', 'error', 'info'
  const [loading, setLoading] = useState(false);

  const API = "/api";

  // DELETE USER
  const handleDelete = async () => {
    setLoading(true);
    setResultType("info");
    setResult("🔄 Processing delete request...");
    try {
      const res = await axios.post(`${API}/admin/delete-user`, {
        user_id: Number(userId),
        confirm: confirm,
      });
      setResultType("success");
      setResult(JSON.stringify(res.data, null, 2));
    } catch (err) {
      setResultType("error");
      setResult(`❌ Error: ${err.response?.data?.detail || err.message}`);
    }
    setLoading(false);
  };

  // SLEEP
  const handleSleep = async () => {
    setLoading(true);
    setResultType("info");
    setResult("⏳ Sending sleep command...");
    try {
      const res = await axios.post(`${API}/admin/sleep`, {
        seconds: Number(sleepTime),
      });
      setResultType("success");
      setResult(JSON.stringify(res.data, null, 2));
    } catch (err) {
      setResultType("error");
      setResult(`❌ Error: ${err.message}`);
    }
    setLoading(false);
  };

  // SHUTDOWN
  const handleShutdown = async () => {
    if (!window.confirm("⚠️ This will shutdown the server. Are you sure?"))
      return;
    setLoading(true);
    setResultType("info");
    setResult("🛑 Sending shutdown command...");
    try {
      const res = await axios.post(`${API}/admin/shutdown`);
      setResultType("success");
      setResult(JSON.stringify(res.data, null, 2));
    } catch (err) {
      setResultType("error");
      setResult(`❌ Server might be down or error: ${err.message}`);
    }
    setLoading(false);
  };

  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6 text-red-600">
        ⚙️ Admin Panel - Dangerous Operations
      </h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        {/* DELETE USER */}
        <div className="border-2 border-red-500 p-4 rounded bg-red-50">
          <h2 className="font-bold text-lg text-red-600 mb-3">
            🗑️ Delete User
          </h2>
          <input
            type="number"
            placeholder="User ID"
            value={userId}
            onChange={(e) => setUserId(e.target.value)}
            className="border p-2 w-full mb-2 rounded"
          />
          <label className="flex items-center mb-3">
            <input
              type="checkbox"
              checked={confirm}
              onChange={(e) => setConfirm(e.target.checked)}
              className="mr-2"
            />
            <span className="font-bold">Confirm delete</span>
          </label>
          <button
            onClick={handleDelete}
            disabled={loading}
            className="bg-red-600 text-white px-4 py-2 rounded font-bold hover:bg-red-700 disabled:bg-gray-400 w-full"
          >
            {loading ? "⏳ Processing..." : "Delete"}
          </button>
        </div>

        {/* SLEEP */}
        <div className="border-2 border-orange-500 p-4 rounded bg-orange-50">
          <h2 className="font-bold text-lg text-orange-600 mb-3">
            ⏳ Sleep Server
          </h2>
          <input
            type="number"
            value={sleepTime}
            onChange={(e) => setSleepTime(e.target.value)}
            placeholder="Seconds"
            className="border p-2 w-full mb-3 rounded"
          />
          <button
            onClick={handleSleep}
            disabled={loading}
            className="bg-orange-600 text-white px-4 py-2 rounded font-bold hover:bg-orange-700 disabled:bg-gray-400 w-full"
          >
            {loading ? "⏳ Processing..." : "Sleep"}
          </button>
        </div>
      </div>

      {/* SHUTDOWN */}
      <div className="mb-8 border-2 border-red-700 p-4 rounded bg-red-100">
        <h2 className="font-bold text-lg text-red-700 mb-3">
          🛑 SHUTDOWN SERVER
        </h2>
        <button
          onClick={handleShutdown}
          disabled={loading}
          className="bg-red-700 text-white px-6 py-3 rounded font-bold hover:bg-red-800 disabled:bg-gray-400 w-full text-lg"
        >
          {loading ? "⏳ Processing..." : "SHUTDOWN"}
        </button>
      </div>

      {/* RESULT CONSOLE */}
      <div
        className={`border-2 p-6 rounded font-mono text-sm ${
          resultType === "success"
            ? "border-green-500 bg-green-50"
            : resultType === "error"
              ? "border-red-500 bg-red-50"
              : resultType === "info"
                ? "border-blue-500 bg-blue-50"
                : "border-gray-300 bg-gray-50"
        }`}
      >
        <h2 className="font-bold mb-3 text-base">
          {resultType === "success" && "✅ Success"}
          {resultType === "error" && "❌ Error"}
          {resultType === "info" && "ℹ️ Info"}
          {!resultType && "📋 Console Output"}
        </h2>
        <pre className="overflow-x-auto whitespace-pre-wrap break-words">
          {result || "(No output yet - run a command above)"}
        </pre>
      </div>

      {/* ADDITIONAL INFO */}
      <div className="mt-8 bg-gray-100 p-4 rounded border-l-4 border-blue-500">
        <h3 className="font-bold mb-2">📚 Documentation</h3>
        <p className="text-sm mb-2">
          These operations demonstrate various server-side vulnerabilities:
        </p>
        <ul className="text-sm space-y-1 ml-4">
          <li>
            • <strong>Delete User:</strong> Demonstrates insecure direct object
            manipulation
          </li>
          <li>
            • <strong>Sleep/Shutdown:</strong> Shows command execution
            capabilities
          </li>
          <li>
            • <strong>Console Output:</strong> Real-time response feedback
          </li>
        </ul>
        <a
          href="/vulnerabilities"
          className="text-blue-600 underline mt-3 inline-block"
        >
          📋 View all vulnerabilities documentation
        </a>
      </div>
    </div>
  );
}
