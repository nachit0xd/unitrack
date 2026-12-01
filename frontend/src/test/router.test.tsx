import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router";
import { afterEach, describe, expect, it } from "vitest";
import { AppRoutes } from "../app/router";

afterEach(cleanup);

describe("AppRoutes", () => {
  it("renders the home route", () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>,
    );

    expect(screen.getByRole("heading", { name: "UniTrack" })).toBeTruthy();
  });

  it("lets the user return home from an unknown route", () => {
    render(
      <MemoryRouter initialEntries={["/ruta-inexistente"]}>
        <AppRoutes />
      </MemoryRouter>,
    );

    expect(
      screen.getByRole("heading", { name: "Página no encontrada" }),
    ).toBeTruthy();
    fireEvent.click(screen.getByRole("link", { name: "Volver al inicio" }));
    expect(screen.getByRole("heading", { name: "UniTrack" })).toBeTruthy();
  });
});
