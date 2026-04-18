import React, { useEffect, useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";

const Profile = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const searchParams = new URLSearchParams(location.search);
  const idParam = searchParams.get("id");
  const profileId = idParam ? parseInt(idParam, 10) : null;

  const localUser = JSON.parse(localStorage.getItem("user") || "null");
  const sessionUser = JSON.parse(
    sessionStorage.getItem("currentUser") || "null",
  );
  const user = localUser || sessionUser;
  const isOwnProfile = Boolean(
    profileId && user?.id && String(profileId) === String(user.id),
  );

  const [targetProfile, setTargetProfile] = useState(null);
  const [saveMessage, setSaveMessage] = useState("");

  useEffect(() => {
    if (!profileId && user?.id) {
      navigate(`/profile?id=${user.id}`, { replace: true });
    }
  }, [profileId, user, navigate]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (profileId) {
      fetchProfile(profileId);
    } else {
      setTargetProfile(null);
      setError("");
    }
  }, [profileId]);

  const fetchProfile = async (id) => {
    setLoading(true);
    setError("");

    try {
      const response = await fetch(`/api/profile?id=${id}`);
      const data = await response.json();

      if (!response.ok || data.error) {
        if (user?.id && isOwnProfile) {
          const fallbackProfile = {
            username: user.username,
            email: user.email,
            role: user.role || "user",
            created_at: null,
            vulnerability: "Local registered user profile",
            flag: "",
            flag_location: "",
          };
          setTargetProfile(fallbackProfile);
          setError("");
        } else {
          setError(data.error || "Không tìm thấy hồ sơ");
          setTargetProfile(null);
        }
      } else {
        setTargetProfile(data);
      }
    } catch (err) {
      setError("Lỗi khi tải hồ sơ");
      setTargetProfile(null);
    } finally {
      setLoading(false);
    }
  };

  if (!user) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center px-4">
        <div className="bg-white p-8 rounded-2xl shadow-xl max-w-md text-center">
          <h1 className="text-3xl font-bold mb-4">Chưa đăng nhập</h1>
          <p className="text-gray-600 mb-6">
            Vui lòng đăng nhập để xem trang profile.
          </p>
          <Link
            to="/login"
            className="inline-flex items-center justify-center px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
          >
            Đi tới trang Login
          </Link>
        </div>
      </div>
    );
  }

  if (profileId) {
    return (
      <div className="min-h-screen bg-slate-100 py-12 px-4">
        <div className="max-w-3xl mx-auto bg-white shadow-2xl rounded-3xl p-10">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-8">
            <div>
              <h1 className="text-3xl font-bold text-slate-900">
                User Profile
              </h1>
            </div>
          </div>

          {loading ? (
            <div className="text-center py-16 text-slate-500">
              Đang tải hồ sơ...
            </div>
          ) : error ? (
            <div className="rounded-3xl border border-red-200 bg-red-50 p-6 text-red-700">
              <p className="font-semibold mb-2">Lỗi</p>
              <p>{error}</p>
              <div className="mt-6 flex flex-wrap gap-3">
                <Link
                  to="/profile"
                  className="px-5 py-3 bg-slate-100 text-slate-800 rounded-lg hover:bg-slate-200 transition"
                >
                  Xem profile cá nhân
                </Link>
              </div>
            </div>
          ) : (
            targetProfile && (
              <>
                <div className="grid grid-cols-1 gap-5 mb-8">
                  <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
                    <p className="text-sm text-slate-500 mb-2">Username</p>
                    <p className="text-xl font-semibold text-slate-900">
                      {targetProfile.username}
                    </p>
                  </div>
                  <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
                    <p className="text-sm text-slate-500 mb-2">Email</p>
                    <p className="text-xl font-semibold text-slate-900">
                      {targetProfile.email}
                    </p>
                  </div>
                  <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
                    <p className="text-sm text-slate-500 mb-2">Role</p>
                    <p className="text-xl font-semibold text-slate-900">
                      {targetProfile.role}
                    </p>
                  </div>
                  <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
                    <p className="text-sm text-slate-500 mb-2">Created At</p>
                    <p className="text-xl font-semibold text-slate-900">
                      {targetProfile.created_at || "N/A"}
                    </p>
                  </div>
                </div>

                {!isOwnProfile && (
                  <div className="rounded-3xl border border-blue-200 bg-blue-50 p-6 mb-8">
                    <p className="font-semibold text-blue-700 mb-3">
                      Thông tin lỗ hổng
                    </p>
                    <p className="text-sm text-slate-600">
                      {targetProfile.vulnerability}
                    </p>
                    <p className="text-sm text-slate-600 mt-2">
                      Flag: {targetProfile.flag}
                    </p>
                    <p className="text-sm text-slate-600">
                      Location: {targetProfile.flag_location}
                    </p>
                  </div>
                )}

                <div className="mt-8 flex flex-wrap gap-3">
                  <Link
                    to="/products"
                    className="px-5 py-3 bg-slate-100 text-slate-800 rounded-lg hover:bg-slate-200 transition"
                  >
                    Quay lại trang chủ
                  </Link>
                </div>
              </>
            )
          )}
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 via-white to-slate-100 flex items-center justify-center py-12 px-4">
      <div className="bg-white shadow-2xl rounded-3xl p-10 w-full max-w-lg">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-slate-900">My Profile</h1>
            <p className="text-sm text-slate-500 mt-1">
              Thông tin tài khoản cá nhân của bạn
            </p>
          </div>
          <span className="inline-flex items-center px-4 py-2 rounded-full bg-blue-50 text-blue-700 text-sm font-semibold">
            {user.role?.toUpperCase() || "USER"}
          </span>
        </div>

        <div className="grid grid-cols-1 gap-5">
          <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
            <p className="text-sm text-slate-500 mb-2">Tên</p>
            <p className="text-xl font-semibold text-slate-900">
              {user.name || user.username}
            </p>
          </div>
          <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
            <p className="text-sm text-slate-500 mb-2">Email</p>
            <p className="text-xl font-semibold text-slate-900">
              {user.email || `${user.username || user.name}@nextrade.vn`}
            </p>
          </div>
          <div className="rounded-3xl border border-slate-200 p-6 bg-slate-50">
            <p className="text-sm text-slate-500 mb-2">Quyền</p>
            <p className="text-xl font-semibold text-slate-900">
              {user.role || "user"}
            </p>
          </div>
        </div>

        <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:justify-between">
          <Link
            to="/products"
            className="text-center px-5 py-3 border border-slate-300 rounded-lg text-slate-700 hover:bg-slate-100 transition"
          >
            Quay lại cửa hàng
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Profile;
