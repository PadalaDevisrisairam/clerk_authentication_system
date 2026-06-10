import {
  SignedIn,
  SignedOut,
  UserButton,
  useAuth,
  RedirectToSignIn,
} from "@clerk/clerk-react";

import { Routes, Route, Link } from "react-router-dom";

function HomePage() {
  return (
    <div>
      <h1>Home Page</h1>
      <Link to="/dashboard">Go to Dashboard</Link>
    </div>
  );
}

function ProtectedDashboard() {
  const { getToken } = useAuth();

  const callBackend = async () => {
    const token = await getToken();

    console.log("CLERK TOKEN:", token);

    const response = await fetch("http://127.0.0.1:8000/protected", {
      method: "GET",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    const data = await response.json();

    console.log(data);
  };

  return (
    <>
      <SignedIn>
        <div>
          <h1>Dashboard 🔐</h1>

          <button onClick={callBackend}>
            Call Backend API
          </button>

          <br />
          <br />

          <UserButton />
        </div>
      </SignedIn>
      <SignedOut>
        {/* Redirect unauthenticated users to sign-in, then back to /dashboard */}
        <RedirectToSignIn />
      </SignedOut>
    </>
  );
}

function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />

      {/* After signing in via the dedicated sign-in page, go straight to /dashboard */}
      
     

      <Route path="/dashboard" element={<ProtectedDashboard />} />
    </Routes>
  );
}

export default App;