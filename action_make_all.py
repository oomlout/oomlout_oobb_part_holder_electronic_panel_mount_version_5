"""Run from the project directory with the OOBB and OOMP v5 libraries on PYTHONPATH."""
import working_oomp
import working_populate
import working_scad


def main(**kwargs):
    build_docs = kwargs.get("run_presentation", kwargs.get("generate_stl", True)
                            and {"true", "3dpr"}.issubset(kwargs.get("modes", ("true", "3dpr"))))
    part_ids = working_populate.main(**kwargs)
    kwargs["part_ids"] = part_ids
    working_oomp.main(**kwargs)
    working_scad.main(**kwargs)
    filtered = kwargs.get("filter") or kwargs.get("part_filter")
    if build_docs:
        import working_presentation
        import working_navigation
        import working_verify
        import working_3mf

        working_presentation.main(**kwargs)
        working_3mf.main(filter=filtered or "", slice_profiles=kwargs.get("slice_profiles", False), publish_readme=False)
        working_navigation.main()
        if filtered:
            return
        working_verify.main(**kwargs)


if __name__ == "__main__":
    main()
    import working_showcase
    working_showcase.main(render=True)
