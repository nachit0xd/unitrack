import { Link, Route, Routes } from "react-router";

export function AppRoutes() {
  return (
    <main>
      <Routes>
        <Route path="/" element={<h1>UniTrack</h1>} />
        <Route
          path="*"
          element={
            <>
              <h1>Página no encontrada</h1>
              <Link to="/">Volver al inicio</Link>
            </>
          }
        />
      </Routes>
    </main>
  );
}
