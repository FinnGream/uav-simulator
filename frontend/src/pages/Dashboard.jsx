import { useAuth } from "../context/AuthContext";

export default function Dashboard() {
  const { user, logout } = useAuth();

  return (
    <div>
      <h1>Dashboard</h1>
      <p>Логин: {user?.login}</p>
      <p>Роль: {user?.role}</p>
      <button onClick={logout}>Выйти</button>
    </div>
  );
}