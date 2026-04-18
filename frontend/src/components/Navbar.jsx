import React from "react";
import { Link } from "react-router-dom";

export default function Navbar() {
  const localUser = JSON.parse(localStorage.getItem("user"));
  const sessionUser = JSON.parse(
    sessionStorage.getItem("currentUser") || "null",
  );
  const user = localUser || sessionUser;

  return (
    <div
      style={{
        background: "#ffffff",
        borderBottom: "1px solid #e0e0e0",
        padding: "16px 24px",
      }}
    >
      <h1 style={{ margin: 0, color: "#34495e", fontSize: "20px" }}>
        NexTrade Corp — Internal Portal
      </h1>
      <div style={{ float: "right", marginTop: "-24px" }}>
        <Link
          to="/vulnerabilities"
          style={{ marginRight: "16px", color: "#e74c3c", fontWeight: "bold" }}
        >
          📋 Vulnerabilities
        </Link>
        {user ? (
          <>
            <Link
              to={user?.id ? `/profile?id=${user.id}` : "/profile"}
              style={{
                marginRight: "16px",
                color: "#001f3f",
                fontWeight: "600",
                textDecoration: "none",
              }}
            >
              Xin chào, {user.name}!
            </Link>
            <Link
              to={user?.id ? `/profile?id=${user.id}` : "/profile"}
              style={{ marginLeft: "0", color: "#3498db" }}
            >
              Profile
            </Link>
          </>
        ) : (
          <Link to="/login" style={{ color: "#3498db" }}>
            Login
          </Link>
        )}
      </div>
    </div>
  );
}
